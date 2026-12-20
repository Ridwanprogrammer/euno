const MODEL = process.env.NVIDIA_MODEL || 'nvidia/nemotron-3-nano-omni-30b-a3b-reasoning'

/**
 * Euno AI Tutor — Appwrite Function.
 * The NVIDIA key is read from a secret function variable, never from the client.
 */
const json = (data, status = 200) =>
  new Response(JSON.stringify(data), {
    status,
    headers: { 'Content-Type': 'application/json' },
  })

export default async function main({ req, log, error }) {
  try {
    const body = typeof req.body === 'string' ? JSON.parse(req.body || '{}') : (req.body || {})
    const question = String(body.content || '').slice(0, 8000)
    const course = body.courseCode ? ' Course context: ' + body.courseCode + '.' : ''
    if (!question) return json({ content: 'Ask me anything about your course.', model_used: MODEL })

    const response = await fetch('https://integrate.api.nvidia.com/v1/chat/completions', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Authorization: 'Bearer ' + process.env.NVIDIA_API_KEY,
      },
      body: JSON.stringify({
        model: MODEL,
        messages: [
          {
            role: 'system',
            content:
              "You are Euno's AI study tutor. Teach with clear explanations, worked examples and follow-up checks. Never invent course facts." +
              course,
          },
          { role: 'user', content: question },
        ],
        max_tokens: 1600,
        temperature: 0.4,
      }),
    })

    const data = await response.json()
    if (!response.ok) {
      error('NVIDIA ' + response.status + ': ' + JSON.stringify(data).slice(0, 400))
      return json({ content: 'The AI service is unavailable right now.', model_used: MODEL }, 502)
    }
    return json({
      content: data.choices?.[0]?.message?.content || 'I could not generate an answer.',
      model_used: data.model || MODEL,
    })
  } catch (err) {
    error('AI tutor failed: ' + String(err))
    return json({ content: 'The AI tutor hit an error. Please try again.', model_used: MODEL }, 500)
  }
}
