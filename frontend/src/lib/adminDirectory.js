import { COLLECTIONS, Query, listDocs } from './appwrite'
import { getCourses } from './eunoData'

async function listAllDocuments(collectionId) {
  const documents = []
  let offset = 0
  const pageSize = 100

  for (;;) {
    const page = await listDocs(collectionId, [Query.limit(pageSize), Query.offset(offset)])
    documents.push(...page)
    if (page.length < pageSize) return documents
    offset += pageSize
  }
}

export async function getAdminDirectory() {
  const [profiles, selections, courses] = await Promise.all([
    listAllDocuments(COLLECTIONS.STUDENT_PROFILES),
    listAllDocuments(COLLECTIONS.STUDENT_COURSES),
    getCourses(),
  ])
  const coursesById = new Map(courses.map((course) => [course.id, course]))
  const selectionsByUser = new Map()

  for (const selection of selections) {
    const selectedCourses = selectionsByUser.get(selection.userId) || []
    const course = coursesById.get(selection.courseId)
    selectedCourses.push(course ? `${course.code} · ${course.title}` : selection.courseId)
    selectionsByUser.set(selection.userId, selectedCourses)
  }

  return profiles
    .map((profile) => ({
      ...profile,
      selectedCourses: selectionsByUser.get(profile.$id) || [],
    }))
    .sort((a, b) => (a.fullName || '').localeCompare(b.fullName || ''))
}
