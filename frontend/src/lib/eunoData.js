/**
 * Euno data adapter.
 *
 * Appwrite stores JSON fields as long strings and uses camelCase keys. These
 * helpers turn documents into the snake_case objects the existing pages were
 * built against, so page components only need their fetch calls swapped.
 */
import {
  COLLECTIONS,
  Query,
  listDocs,
  createDoc,
  updateDoc,
  deleteDoc,
  functions,
  Permission,
  Role,
  isOfflineMode,
} from './appwrite'
import { enrichNormalizedTopic } from '../data/topicEnrichments'
import { normalizeRecommended } from './academicOnboarding'
import { getStudentCourseIds } from './studentData'

const PAGE = 100

function parseJSON(value, fallback) {
  if (value === null || value === undefined || value === '') return fallback
  if (typeof value === 'object') return value
  try { return JSON.parse(value) } catch { return fallback }
}

async function listAll(collectionId, queries = []) {
  const all = []
  let offset = 0
  for (;;) {
    const batch = await listDocs(collectionId, [...queries, Query.limit(PAGE), Query.offset(offset)])
    all.push(...batch)
    if (batch.length < PAGE) break
    offset += PAGE
  }
  return all
}

function ownPermissions(userId) {
  return [Permission.read(Role.user(userId)), Permission.write(Role.user(userId))]
}

const DEMO_DISCIPLINES = [
  { $id: 'demo-mathematics', name: 'Mathematics', slug: 'mathematics', icon: 'math', color: '#01a9fe', order: 1, isActive: true },
]

const DEMO_FLOW = {
  startNodeId: 'domain-review',
  foundation: {
    title: 'Start with the key idea',
    explanation: 'A function assigns exactly one output to every valid input. The domain describes which inputs are allowed, while the range describes which outputs are possible.',
    sections: [
      {
        kind: 'concept',
        title: 'Domain and range',
        content: 'For $f(x)=1/(x-2)$, the input $x=2$ is excluded because it makes the denominator zero. For $g(x)=x^2$, every real input is allowed, but the output can never be negative.',
      },
    ],
    example: 'For $h(x)=\\sqrt{x-5}$, require $x-5\\ge0$. Therefore, the domain is $x\\ge5$.',
    mentalModel: 'Think of the domain as the allowed inputs and the range as the outputs actually produced.',
    media: {
      src: '/media/mth201-domain-range.svg',
      alt: 'Graphs showing domain restrictions and range for 1/x^2 and sqrt(x)',
      caption: 'Domain restricts what goes in; range is what the rule actually outputs.',
    },
  },
  nodes: [
    {
      id: 'domain-review',
      kind: 'question',
      conceptId: 'domain',
      title: 'Domain',
      explanation: 'A domain restriction often comes from values that make a denominator zero or place a negative number under an even root.',
      exampleTitle: 'Check the denominator',
      example: 'For $f(x)=1/(x-2)$, solve $x-2=0$. The result $x=2$ is excluded from the domain.',
      prompt: 'Which value is outside the domain of $f(x) = 1/(x-2)$?',
      question: {
        prompt: 'Which value is outside the domain of $f(x) = 1/(x-2)$?',
        choices: [
          { id: 'two', text: '$x=2$' },
          { id: 'three', text: '$x=3$' },
        ],
      },
      outcomes: {
        two: { feedback: 'Correct. $x-2=0$ would make the denominator zero, so $2$ is excluded.', conceptStatus: 'understood', nextNodeId: 'range-review' },
        three: { feedback: 'Not quite. Substituting $x=3$ gives $1/(3-2)=1$, which is valid. Look for the value that makes the denominator zero.', conceptStatus: 'needs_review', misconceptionId: 'domain-denominator', nextNodeId: 'range-review' },
      },
    },
    {
      id: 'range-review',
      kind: 'question',
      conceptId: 'range',
      title: 'Range',
      explanation: 'The range is the set of outputs a function can produce. Consider what values are possible after applying the rule to every allowed input.',
      exampleTitle: 'Square outputs',
      example: 'For $g(x)=x^2$, inputs $2$ and $-2$ both produce $4$, and no real input produces a negative output.',
      prompt: 'For $g(x)=x^2$, what is the range for real inputs?',
      question: {
        prompt: 'For $g(x)=x^2$, what is the range for real inputs?',
        choices: [
          { id: 'nonnegative', text: 'All non-negative real numbers' },
          { id: 'all-real', text: 'All real numbers' },
        ],
      },
      outcomes: {
        nonnegative: { feedback: 'Correct. Squaring a real number cannot produce a negative result.', conceptStatus: 'understood', nextNodeId: null },
        'all-real': { feedback: 'Not quite. Although $x$ can be any real number, $x^2$ is never negative.', conceptStatus: 'needs_review', misconceptionId: 'range-negative', nextNodeId: null },
      },
    },
  ],
}

const DEMO_COURSES = [
  {
    id: 'demo-mth201',
    code: 'MTH201',
    title: 'Mathematical Methods I',
    description: 'A preview of functions, differentiation, integration, and multivariable ideas.',
    discipline: DEMO_DISCIPLINES[0],
    level: 'Undergraduate',
    semester: 'First semester',
    credits: 3,
    order: 1,
  },
]

const DEMO_TOPICS = [
  {
    id: 'demo-mth201-t1',
    topic_id: 'mth201-t1',
    title: 'Functions, Domain and Range',
    notes: `# Functions, Domain and Range

## Definition

A function assigns exactly one output to each valid input.

## Domain

The **domain** is the set of allowed input values. For example, $f(x)=\\frac{1}{x-2}$ excludes $x=2$ because division by zero is undefined.

## Range

The **range** is the set of outputs that the function actually produces. For $g(x)=x^2$, the range is $y \\ge 0$.

## Worked example

Find the domain of $h(x)=\\sqrt{x-5}$.

The expression inside the square root must be non-negative:

$$x-5 \\ge 0 \\Rightarrow x \\ge 5$$

Therefore, the domain is $[5,\\infty)$.`,
    learning_guide: { mentalModel: DEMO_FLOW.foundation.mentalModel, sessionFlow: DEMO_FLOW },
    order: 1,
    estimated_read_time: 8,
    is_active: true,
    course_code: 'MTH201',
    course: DEMO_COURSES[0],
  },
  {
    id: 'demo-mth201-t2',
    topic_id: 'mth201-t2',
    title: 'Differentiation and Rate of Change',
    notes: `# Differentiation and Rate of Change

## Concept

A derivative measures instantaneous rate of change.

$$f'(a)=\\lim_{h\\to0}\\frac{f(a+h)-f(a)}{h}$$

## Example

For $f(x)=x^2$:

$$f'(x)=2x$$

At $x=3$, the instantaneous rate of change is $6$.`,
    learning_guide: { mentalModel: DEMO_FLOW.foundation.mentalModel, sessionFlow: DEMO_FLOW },
    order: 2,
    estimated_read_time: 6,
    is_active: true,
    course_code: 'MTH201',
    course: DEMO_COURSES[0],
  },
]

const DEMO_GLOSSARY = [
  {
    id: 'demo-domain',
    term: 'Domain',
    slug: 'domain',
    short_definition: 'The set of allowed input values for a function.',
    full_definition: 'The domain contains every input for which the function rule produces a valid, real-valued result.',
    latex_formula: '\\operatorname{Dom}(f)=\\{x\\in\\mathbb R:f(x)\\text{ is defined}\\}',
    discipline: DEMO_DISCIPLINES[0],
    category: 'Functions',
    related_courses: ['MTH201'],
    related_topics: ['mth201-t1'],
    related_terms: ['range'],
    worked_examples: ['$f(x)=1/(x-2)$ has domain $\\mathbb R\\setminus\\{2\\}$.'],
    difficulty: 'beginner',
    is_featured: true,
  },
  {
    id: 'demo-range',
    term: 'Range',
    slug: 'range',
    short_definition: 'The set of outputs actually produced by a function.',
    full_definition: 'The range consists of every value that can occur as an output of a function.',
    latex_formula: '\\operatorname{Ran}(f)=\\{f(x):x\\in\\operatorname{Dom}(f)\\}',
    discipline: DEMO_DISCIPLINES[0],
    category: 'Functions',
    related_courses: ['MTH201'],
    related_topics: ['mth201-t1'],
    related_terms: ['domain'],
    worked_examples: ['$g(x)=x^2$ has range $[0,\\infty)$.'],
    difficulty: 'beginner',
    is_featured: true,
  },
]

/* ---------------------------- normalizers ---------------------------- */

export function normalizeDiscipline(doc) {
  if (!doc) return null
  return {
    id: doc.$id,
    name: doc.name || '',
    slug: doc.slug || '',
    icon: doc.icon || '',
    color: doc.color || '',
    order: doc.order || 0,
    is_active: doc.isActive ?? true,
  }
}

export function normalizeCourse(doc, discipline = null) {
  if (!doc) return null
  return {
    id: doc.$id,
    code: doc.code || '',
    title: doc.title || '',
    description: doc.description || '',
    discipline: normalizeDiscipline(discipline),
    discipline_id: doc.disciplineId || null,
    level: doc.level || '',
    semester: doc.semester || '',
    credits: doc.credits ?? 3,
    order: doc.order || 0,
    is_active: doc.isActive ?? true,
  }
}

export function normalizeTopic(doc, course = null, progress = null) {
  if (!doc) return null
  return enrichNormalizedTopic({
    id: doc.$id,
    topic_id: doc.topicId || doc.$id,
    title: doc.title || '',
    notes: doc.notes || '',
    learning_guide: parseJSON(`${doc.learningGuide || ''}${doc.learningGuide2 || ''}`, {}),
    order: doc.order || 0,
    estimated_read_time: doc.estimatedReadTime || 0,
    is_active: doc.isActive ?? true,
    course_code: course?.code || '',
    course: course ? normalizeCourse(course) : undefined,
    user_progress: progress
      ? {
          is_completed: progress.isCompleted ?? false,
          completed: progress.isCompleted ?? false,
          status: progress.isCompleted ? 'completed' : 'in_progress',
          completion_percentage: progress.completionPercentage ?? 0,
          time_spent: progress.timeSpent ?? 0,
        }
      : null,
  })
}

export function normalizeGlossary(doc, discipline = null) {
  if (!doc) return null
  return {
    id: doc.$id,
    term: doc.term || '',
    slug: doc.slug || '',
    short_definition: doc.shortDefinition || '',
    full_definition: doc.fullDefinition || '',
    formal_definition: doc.formalDefinition || '',
    discipline: normalizeDiscipline(discipline),
    category: doc.category || '',
    related_courses: parseJSON(doc.relatedCourses, []),
    related_topics: parseJSON(doc.relatedTopics, []),
    related_terms: parseJSON(doc.relatedTerms, []),
    worked_examples: parseJSON(doc.workedExamples, []),
    difficulty: doc.difficulty || 'beginner',
    is_featured: doc.isFeatured ?? false,
    view_count: doc.viewCount || 0,
  }
}

/* ---------------------------- catalog reads ---------------------------- */

let disciplineCache = null

export async function getDisciplines() {
  if (isOfflineMode()) {
    return DEMO_DISCIPLINES.map(normalizeDiscipline)
  }
  if (!disciplineCache) {
    disciplineCache = await listAll(COLLECTIONS.DISCIPLINES, [Query.orderAsc('order')])
  }
  return disciplineCache.map(normalizeDiscipline)
}

export async function getRecommendedMappings() {
  if (isOfflineMode()) {
    return [{
      id: 'demo-rec-mth201',
      disciplineId: 'computer-science',
      level: '200L',
      semester: '1st Semester',
      courseId: 'MTH201',
      order: 1,
      isActive: true,
    }]
  }
  const docs = await listAll(COLLECTIONS.RECOMMENDED_COURSES)
  return docs.map(normalizeRecommended).filter((row) => row && row.isActive)
}

export async function getCourses() {
  if (isOfflineMode()) {
    return DEMO_COURSES.map((course) => ({
      ...course,
      topics: DEMO_TOPICS.filter((topic) => topic.course_code === course.code).map((topic) => ({
        ...topic,
        course,
      })),
    }))
  }
  const [docs, disciplines] = await Promise.all([
    listAll(COLLECTIONS.COURSES, [Query.orderAsc('order')]),
    getDisciplines(),
  ])
  const byId = new Map(disciplines.map((d) => [d.id, d]))
  const courses = docs.map((d) => normalizeCourse(d, byId.get(d.disciplineId)))

  const topics = await listAll(COLLECTIONS.TOPICS, [Query.orderAsc('order')])
  const byCourse = new Map()
  topics.forEach((t) => {
    const key = t.courseId
    if (!byCourse.has(key)) byCourse.set(key, [])
    byCourse.get(key).push(normalizeTopic(t))
  })
  return courses.map((c) => ({
    ...c,
    topics: (byCourse.get(c.id) || []).map((t) => ({ ...t, course: c })),
  }))
}

export async function getStudentCourses(userId) {
  const courses = await getCourses()
  if (isOfflineMode()) return courses
  if (!userId) return []

  const selectedIds = new Set(await getStudentCourseIds(userId))
  return courses.filter((course) => selectedIds.has(course.id))
}

export async function getCourseByCode(code) {
  if (isOfflineMode()) {
    const courses = await getCourses()
    return courses.find((c) => c.code?.toLowerCase() === String(code).toLowerCase()) || null
  }
  const courses = await getCourses()
  return courses.find((c) => c.code?.toLowerCase() === String(code).toLowerCase()) || null
}

export async function getTopicByTopicId(topicId) {
  if (isOfflineMode()) {
    const topic = DEMO_TOPICS.find((item) => item.topic_id === topicId || item.id === topicId)
    return topic ? { ...topic } : null
  }
  const docs = await listDocs(COLLECTIONS.TOPICS, [Query.equal('topicId', topicId), Query.limit(1)])
  if (!docs.length) return null
  const courses = await getCourses()
  const course = courses.find((c) => c.id === docs[0].courseId) || null
  return normalizeTopic(docs[0], course)
}

export async function getAllTopics(userId) {
  if (isOfflineMode()) {
    let progress = {}
    try {
      progress = JSON.parse(localStorage.getItem('euno-demo-progress') || '{}')
    } catch {
      progress = {}
    }
    return DEMO_TOPICS.map((topic) => ({
      ...topic,
      user_progress: progress[topic.topic_id]
        ? { is_completed: true, completed: true, status: 'completed', completion_percentage: 100, time_spent: 0 }
        : null,
    }))
  }
  const [courses, docs] = await Promise.all([
    getCourses(),
    listAll(COLLECTIONS.TOPICS, [Query.orderAsc('order')]),
  ])
  let progressDocs = []
  if (userId) {
    progressDocs = await listAll(COLLECTIONS.PROGRESS, [Query.equal('userId', userId)])
  }
  const progressByTopic = new Map(progressDocs.map((p) => [p.topicId, p]))
  const courseById = new Map(courses.map((c) => [c.id, c]))
  return docs.map((d) => normalizeTopic(d, courseById.get(d.courseId) || null, progressByTopic.get(d.$id)))
}

export async function getGlossaryTerms() {
  if (isOfflineMode()) {
    return DEMO_GLOSSARY.map((term) => ({ ...term }))
  }
  const [docs, disciplines] = await Promise.all([
    listAll(COLLECTIONS.GLOSSARY, [Query.orderAsc('term')]),
    getDisciplines(),
  ])
  const byId = new Map(disciplines.map((d) => [d.id, d]))
  return docs.map((d) => normalizeGlossary(d, byId.get(d.disciplineId)))
}

/* -------------------------- learning sessions -------------------------- */

function fromLearningSession(doc) {
  if (!doc) return null
  return {
    id: doc.$id,
    current_node_id: doc.currentNodeId || '',
    responses: parseJSON(doc.responses, []),
    concept_states: parseJSON(doc.conceptStates, {}),
    misconceptions: parseJSON(doc.misconceptions, []),
    pending_choice_id: doc.pendingChoiceId || '',
    is_completed: doc.isCompleted ?? false,
  }
}

export async function getLearningSession(userId, topicId) {
  if (isOfflineMode()) {
    const key = `euno-demo-learning:${topicId}`
    const saved = localStorage.getItem(key)
    if (!saved) return null
    try {
      return JSON.parse(saved)
    } catch {
      return null
    }
  }
  const docs = await listDocs(COLLECTIONS.LEARNING_SESSIONS, [
    Query.equal('userId', userId),
    Query.equal('topicId', topicId),
    Query.limit(1),
  ])
  return docs.length ? fromLearningSession(docs[0]) : null
}

export async function saveLearningSession(userId, topicId, session, existingId) {
  if (isOfflineMode()) {
    const key = `euno-demo-learning:${topicId}`
    const saved = {
      id: existingId || `demo-learning:${topicId}`,
      ...session,
    }
    localStorage.setItem(key, JSON.stringify(saved))
    if (session.is_completed) {
      let progress = {}
      try {
        progress = JSON.parse(localStorage.getItem('euno-demo-progress') || '{}')
      } catch {
        progress = {}
      }
      progress[topicId] = true
      localStorage.setItem('euno-demo-progress', JSON.stringify(progress))
    }
    return saved
  }
  const data = {
    userId,
    topicId,
    currentNodeId: session.current_node_id || '',
    responses: JSON.stringify(session.responses || []),
    conceptStates: JSON.stringify(session.concept_states || {}),
    misconceptions: JSON.stringify(session.misconceptions || []),
    pendingChoiceId: session.pending_choice_id || '',
    isCompleted: Boolean(session.is_completed),
  }
  if (existingId) return fromLearningSession(await updateDoc(COLLECTIONS.LEARNING_SESSIONS, existingId, data))
  return fromLearningSession(
    await createDoc(COLLECTIONS.LEARNING_SESSIONS, data, undefined, ownPermissions(userId))
  )
}

/* ------------------------------ chat data ------------------------------ */

function fromSession(doc, messages = []) {
  return {
    id: doc.$id,
    title: doc.title || 'New Chat',
    course_id: doc.courseId || null,
    topic_id: doc.topicId || null,
    is_archived: doc.isArchived ?? false,
    is_pinned: doc.isPinned ?? false,
    message_count: doc.messageCount || 0,
    created_at: doc.$createdAt,
    last_message_at: doc.lastMessageAt || doc.$updatedAt,
    messages,
  }
}

function fromMessage(doc) {
  return {
    id: doc.$id,
    role: doc.role,
    content: doc.content,
    attachments: parseJSON(doc.attachments, []),
    created_at: doc.$createdAt,
    model_used: doc.modelUsed || '',
  }
}

export async function getChatSessions(userId) {
  if (isOfflineMode()) {
    try {
      return JSON.parse(localStorage.getItem('euno-demo-chat-sessions') || '[]')
    } catch {
      return []
    }
  }
  const docs = await listAll(COLLECTIONS.CHAT_SESSIONS, [
    Query.equal('userId', userId),
    Query.orderDesc('$createdAt'),
  ])
  return Promise.all(docs.map(async (d) => {
    const messages = await listAll(COLLECTIONS.MESSAGES, [
      Query.equal('sessionId', d.$id),
      Query.orderAsc('$createdAt'),
    ])
    return fromSession(d, messages.map(fromMessage))
  }))
}

export async function createChatSession(userId, payload = {}) {
  if (isOfflineMode()) {
    const session = {
      id: `demo-chat-${Date.now()}`,
      title: payload.title || 'New Chat',
      course_id: payload.course_id || null,
      topic_id: payload.topic_id || null,
      is_archived: false,
      is_pinned: false,
      message_count: 0,
      created_at: new Date().toISOString(),
      last_message_at: new Date().toISOString(),
      messages: [],
    }
    const sessions = await getChatSessions(userId)
    localStorage.setItem('euno-demo-chat-sessions', JSON.stringify([session, ...sessions]))
    return session
  }
  const doc = await createDoc(
    COLLECTIONS.CHAT_SESSIONS,
    {
      userId,
      courseId: payload.course_id || '',
      topicId: payload.topic_id || '',
      title: payload.title || 'New Chat',
      isArchived: false,
      isPinned: false,
      messageCount: 0,
    },
    undefined,
    ownPermissions(userId)
  )
  return fromSession(doc, [])
}

export async function updateChatSessionTitle(sessionId, title) {
  const cleanTitle = String(title || '').trim()
  if (!sessionId || !cleanTitle) return
  if (isOfflineMode()) {
    const sessions = await getChatSessions('offline-demo-user')
    localStorage.setItem(
      'euno-demo-chat-sessions',
      JSON.stringify(sessions.map((session) => session.id === sessionId ? { ...session, title: cleanTitle } : session))
    )
    return
  }
  return updateDoc(COLLECTIONS.CHAT_SESSIONS, sessionId, { title: cleanTitle })
}

export async function deleteChatSession(sessionId) {
  if (isOfflineMode()) {
    const sessions = await getChatSessions('offline-demo-user')
    localStorage.setItem(
      'euno-demo-chat-sessions',
      JSON.stringify(sessions.filter((session) => session.id !== sessionId))
    )
    return
  }
  return deleteDoc(COLLECTIONS.CHAT_SESSIONS, sessionId)
}

export async function createChatMessage(userId, sessionId, payload = {}) {
  if (isOfflineMode()) {
    const sessions = await getChatSessions(userId)
    const message = {
      id: `demo-message-${Date.now()}`,
      role: payload.role || 'user',
      content: payload.content || '',
      attachments: payload.attachments || [],
      created_at: new Date().toISOString(),
      model_used: payload.model_used || '',
    }
    const updated = sessions.map((session) => session.id === sessionId
      ? {
          ...session,
          messages: [...(session.messages || []), message],
          message_count: (session.message_count || 0) + 1,
          last_message_at: message.created_at,
        }
      : session)
    localStorage.setItem('euno-demo-chat-sessions', JSON.stringify(updated))
    return message
  }
  const doc = await createDoc(
    COLLECTIONS.MESSAGES,
    {
      sessionId,
      role: payload.role || 'user',
      content: payload.content || '',
      attachments: JSON.stringify(payload.attachments || []),
      modelUsed: payload.model_used || '',
    },
    undefined,
    ownPermissions(userId)
  )
  return fromMessage(doc)
}

/** Ask the Euno AI Tutor Appwrite Function (the API key stays server-side). */
export async function requestAiReply(sessionId, content, courseCode, discipline) {
  if (isOfflineMode()) {
    const ctx = courseCode && courseCode !== 'ALL' ? ` for ${courseCode}` : ''
    return {
      content: `This is a local demo response${ctx}. Try this study step: identify the key definition, write one example, then explain it in your own words before checking the answer.`,
      model_used: 'offline-demo',
    }
  }
  // Build combined context: course code + discipline if available
  const codePart = courseCode || ''
  const discPart = discipline ? ` (${discipline})` : ''
  const combinedCode = codePart + discPart

  const execution = await functions.createExecution({
    functionId: import.meta.env.VITE_APPWRITE_AI_FUNCTION_ID || 'euno-ai-tutor',
    body: JSON.stringify({ sessionId, content, courseCode: combinedCode, discipline }),
    async: false,
  })

  const raw = execution.response ?? execution.responseBody ?? ''
  let payload = {}
  try {
    payload = typeof raw === 'string' ? JSON.parse(raw) : raw || {}
  } catch {
    payload = { content: String(raw || '') }
  }

  const status = execution.status || ''
  if (status === 'failed' || status === 'error' || !payload.content) {
    console.error('[Euno AI] execution failed', {
      status,
      statusCode: execution.statusCode,
      response: String(raw).slice(0, 300),
      stderr: execution.stderr,
    })
    throw new Error(payload.error || 'AI Tutor is temporarily unavailable.')
  }
  return { content: payload.content, model_used: payload.model_used || '' }
}

/** Ask the AI Tutor Function to name a chat from its first message. */
export async function requestAiChatTitle(content, courseCode, discipline) {
  if (isOfflineMode() || !content) return { title: '' }
  const codePart = courseCode || ''
  const discPart = discipline ? ` (${discipline})` : ''

  const execution = await functions.createExecution({
    functionId: import.meta.env.VITE_APPWRITE_AI_FUNCTION_ID || 'euno-ai-tutor',
    body: JSON.stringify({
      action: 'title',
      content,
      courseCode: codePart + discPart,
      discipline,
    }),
    async: false,
  })

  const raw = execution.response ?? execution.responseBody ?? ''
  let payload = {}
  try {
    payload = typeof raw === 'string' ? JSON.parse(raw) : raw || {}
  } catch {
    payload = {}
  }
  const status = execution.status || ''
  if (status === 'failed' || status === 'error') {
    console.error('[Euno AI] title execution failed', {
      status,
      statusCode: execution.statusCode,
      response: String(raw).slice(0, 200),
    })
    return { title: '' }
  }
  return { title: String(payload.title || '').trim() }
}
