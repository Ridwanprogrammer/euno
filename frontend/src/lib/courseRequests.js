import {
  COLLECTIONS,
  Permission,
  Query,
  Role,
  createDoc,
  listDocs,
  updateDoc,
} from './appwrite'

const PAGE = 100

export function normalizeCourseRequest(doc) {
  if (!doc) return null
  return {
    id: doc.$id,
    userId: doc.userId || '',
    userEmail: doc.userEmail || '',
    code: doc.code || '',
    title: doc.title || '',
    level: doc.level || '',
    semester: doc.semester || '',
    discipline: doc.discipline || '',
    note: doc.note || '',
    status: doc.status || 'pending',
    createdAt: doc.$createdAt || '',
  }
}

export async function createCourseRequest(user, { code, title, level, semester, discipline, note }) {
  if (!user?.$id) throw new Error('Sign in before requesting a course.')
  const cleanCode = String(code || '').trim().toUpperCase()
  const cleanTitle = String(title || '').trim()
  if (!cleanCode) throw new Error('Enter the course code.')
  if (!cleanTitle) throw new Error('Enter the course title.')

  const doc = await createDoc(
    COLLECTIONS.COURSE_REQUESTS,
    {
      userId: user.$id,
      userEmail: user.email || '',
      code: cleanCode,
      title: cleanTitle,
      level: level || '',
      semester: semester || '',
      discipline: discipline || '',
      note: String(note || '').trim(),
      status: 'pending',
    },
    undefined,
    [
      Permission.read(Role.user(user.$id)),
      Permission.update(Role.user(user.$id)),
      Permission.delete(Role.user(user.$id)),
    ]
  )
  return normalizeCourseRequest(doc)
}

export async function getMyCourseRequests(userId) {
  if (!userId) return []
  const docs = await listDocs(COLLECTIONS.COURSE_REQUESTS, [
    Query.equal('userId', userId),
    Query.orderDesc('$createdAt'),
    Query.limit(50),
  ])
  return docs.map(normalizeCourseRequest)
}

export async function listAllCourseRequests() {
  const all = []
  let offset = 0
  for (;;) {
    const batch = await listDocs(COLLECTIONS.COURSE_REQUESTS, [
      Query.orderDesc('$createdAt'),
      Query.limit(PAGE),
      Query.offset(offset),
    ])
    all.push(...batch)
    if (batch.length < PAGE) break
    offset += PAGE
  }
  return all.map(normalizeCourseRequest)
}

export async function updateCourseRequestStatus(requestId, status) {
  const doc = await updateDoc(COLLECTIONS.COURSE_REQUESTS, requestId, { status })
  return normalizeCourseRequest(doc)
}
