const PRIMARY_MODEL = process.env.NVIDIA_MODEL || 'qwen/qwen4-35b-a3b'
const DEFAULT_FALLBACK_MODELS = [
  'nvidia/nemotron-3-nano-omni-30b-a3b-reasoning',
  'nvidia/nemotron-3.5-super-vl-120b-a12b',
]
const FALLBACK_MODELS = (process.env.NVIDIA_FALLBACK_MODELS || '')
  .split(',')
  .map((model) => model.trim())
  .filter(Boolean)
const MODELS = [...new Set([PRIMARY_MODEL, ...FALLBACK_MODELS, ...DEFAULT_FALLBACK_MODELS].filter(Boolean))]
const ATTEMPT_TIMEOUT_MS = 18000
const TITLE_TIMEOUT_MS = 10000
const SYSTEM_PROMPT =
  "You are Euno's AI study tutor. Teach with clear explanations, worked examples and follow-up checks. Never invent course facts."
const TITLE_PROMPT =
  'You name study chats. Given the student\'s first message, reply with ONLY a short chat title: 2 to 6 words, sentence case, no quotes, no emoji, no trailing punctuation. Name the actual topic being studied. Never answer the question itself.'

/**
 * Euno AI Tutor — Appwrite Function.
 * The NVIDIA key is read from a secret function variable, never from the client.
 * Tries the preferred model first and falls back to alternate NVIDIA models
 * when a model errors, is rate-limited, times out, or returns no content.
 *
 * Supports two actions:
 *  - "reply" (default): answer the student's message.
 *  - "title": generate a short, descriptive chat title from the first message.
 */
const json = (data, status = 200) =>
  new Response(JSON.stringify(data), {
    status,
    headers: { 'Content-Type': 'application/json' },
  })

async function tryModel({
  model,
  question,
  course = '',
  systemPrompt = SYSTEM_PROMPT,
  maxTokens = 1600,
  temperature = 0.4,
  timeoutMs = ATTEMPT_TIMEOUT_MS,
}) {
  const response = await fetch('https://integrate.api.nvidia.com/v1/chat/completions', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      Authorization: 'Bearer ' + process.env.NVIDIA_API_KEY,
    },
    body: JSON.stringify({
      model,
      messages: [
        { role: 'system', content: systemPrompt + course },
        { role: 'user', content: question },
      ],
      max_tokens: maxTokens,
      temperature,
    }),
    signal: AbortSignal.timeout(timeoutMs),
  })

  let data = null
  try {
    data = await response.json()
  } catch {
    data = null
  }

  const content = String(data?.choices?.[0]?.message?.content || '').trim()
  if (!response.ok) {
    const message = (data?.error?.message || data?.detail || JSON.stringify(data || {})).slice(0, 300)
    return { ok: false, status: response.status, error: message }
  }
  if (!content) {
    return { ok: false, status: response.status, error: 'Model returned an empty response.' }
  }
  return { ok: true, content, modelUsed: data?.model || model }
}

function cleanTitle(raw) {
  let title = String(raw || '')
    .split(/\r?\n/)
    .map((line) => line.trim())
    .find(Boolean) || ''
  title = title.replace(/^title\s*:\s*/i, '')
  title = title.replace(/^["'`“”‘’#*\s-]+/, '').replace(/["'`“”‘’#*.\s!?:;]+$/, '')
  title = title.replace(/\s+/g, ' ').trim()
  const words = title.split(' ').filter(Boolean)
  if (words.length > 8) title = words.slice(0, 8).join(' ')
  if (title.length > 64) title = title.slice(0, 64).replace(/\s+\S*$/, '')
  return title
}

async function generateReply({ question, course, log }) {
  const failures = []
  for (const model of MODELS) {
    try {
      const result = await tryModel({ model, question, course })
      if (result.ok) {
        if (model !== MODELS[0]) log(`Fallback model answered: ${result.modelUsed}`)
        return { ok: true, content: result.content, modelUsed: result.modelUsed }
      }
      failures.push(`${model}: ${result.status} ${result.error}`)
      log(`Model failed: ${model} (${result.status}) ${result.error}`)
      if (result.status === 401 || result.status === 403) break
    } catch (err) {
      const reason = err?.name === 'TimeoutError' ? 'timed out' : String(err?.message || err)
      failures.push(`${model}: ${reason}`)
      log(`Model error: ${model} ${reason}`)
    }
  }
  return { ok: false, failures }
}

async function generateTitle({ prompt, course, log }) {
  const failures = []
  for (const model of MODELS) {
    try {
      const result = await tryModel({
        model,
        question: prompt,
        course,
        systemPrompt: TITLE_PROMPT,
        maxTokens: 256,
        temperature: 0.3,
        timeoutMs: TITLE_TIMEOUT_MS,
      })
      if (result.ok) {
        const title = cleanTitle(result.content)
        if (title) return { ok: true, title, modelUsed: result.modelUsed }
        failures.push(`${model}: empty title`)
      } else {
        failures.push(`${model}: ${result.status} ${result.error}`)
        log(`Title model failed: ${model} (${result.status}) ${result.error}`)
        if (result.status === 401 || result.status === 403) break
      }
    } catch (err) {
      const reason = err?.name === 'TimeoutError' ? 'timed out' : String(err?.message || err)
      failures.push(`${model}: ${reason}`)
      log(`Title model error: ${model} ${reason}`)
    }
  }
  return { ok: false, failures }
}

export default async function main({ req, log, error }) {
  try {
    const body = typeof req.body === 'string' ? JSON.parse(req.body || '{}') : (req.body || {})
    const action = String(body.action || 'reply')
    const courseCode = body.courseCode || ''
    const courseContext = courseCode ? ' Course context: ' + courseCode + '.' : ''
    const disciplineContext = body.discipline ? ' Discipline: ' + body.discipline + '.' : ''
    const course = courseContext + disciplineContext

    if (action === 'title') {
      const prompt = String(body.content || '').trim().slice(0, 1200)
      if (!prompt) return json({ title: '' })
      const result = await generateTitle({ prompt, course, log })
      if (result.ok) {
        if (result.modelUsed && result.modelUsed !== MODELS[0]) log(`Title generated by fallback: ${result.modelUsed}`)
        return json({ title: result.title, model_used: result.modelUsed })
      }
      error('All title models failed: ' + (result.failures || []).join(' | ').slice(0, 500))
      return json({ title: '', model_used: MODELS[0] })
    }

    const question = String(body.content || '').slice(0, 8000)
    if (!question) return json({ content: 'Ask me anything about your course.', model_used: MODELS[0] })

    const result = await generateReply({ question, course, log })
    if (result.ok) return json({ content: result.content, model_used: result.modelUsed })

    error('All NVIDIA models failed: ' + (result.failures || []).join(' | ').slice(0, 800))
    return json({ content: 'The AI service is unavailable right now.', model_used: MODELS[0] }, 502)
  } catch (err) {
    error('AI tutor failed: ' + String(err))
    return json({ content: 'The AI tutor hit an error. Please try again.', model_used: MODELS[0] }, 500)
  }
}
