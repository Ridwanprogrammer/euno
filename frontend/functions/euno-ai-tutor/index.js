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
const SYSTEM_PROMPT =
  "You are Euno's AI study tutor. Teach with clear explanations, worked examples and follow-up checks. Never invent course facts."

/**
 * Euno AI Tutor — Appwrite Function.
 * The NVIDIA key is read from a secret function variable, never from the client.
 * Tries the preferred model first and falls back to alternate NVIDIA models
 * when a model errors, is rate-limited, times out, or returns no content.
 */
const json = (data, status = 200) =>
  new Response(JSON.stringify(data), {
    status,
    headers: { 'Content-Type': 'application/json' },
  })

async function tryModel({ model, question, course }) {
  const response = await fetch('https://integrate.api.nvidia.com/v1/chat/completions', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      Authorization: 'Bearer ' + process.env.NVIDIA_API_KEY,
    },
    body: JSON.stringify({
      model,
      messages: [
        { role: 'system', content: SYSTEM_PROMPT + course },
        { role: 'user', content: question },
      ],
      max_tokens: 1600,
      temperature: 0.4,
    }),
    signal: AbortSignal.timeout(ATTEMPT_TIMEOUT_MS),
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

export default async function main({ req, log, error }) {
  try {
    const body = typeof req.body === 'string' ? JSON.parse(req.body || '{}') : (req.body || {})
    const question = String(body.content || '').slice(0, 8000)
    const courseCode = body.courseCode || ''
    const courseContext = courseCode ? ' Course context: ' + courseCode + '.' : ''
    const disciplineContext = body.discipline ? ' Discipline: ' + body.discipline + '.' : ''
    const course = courseContext + disciplineContext
    if (!question) return json({ content: 'Ask me anything about your course.', model_used: MODELS[0] })

    const failures = []
    for (const model of MODELS) {
      try {
        const result = await tryModel({ model, question, course })
        if (result.ok) {
          if (model !== MODELS[0]) log(`Fallback model answered: ${result.modelUsed}`)
          return json({ content: result.content, model_used: result.modelUsed })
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

    error('All NVIDIA models failed: ' + failures.join(' | ').slice(0, 800))
    return json({ content: 'The AI service is unavailable right now.', model_used: MODELS[0] }, 502)
  } catch (err) {
    error('AI tutor failed: ' + String(err))
    return json({ content: 'The AI tutor hit an error. Please try again.', model_used: MODELS[0] }, 500)
  }
}
