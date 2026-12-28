import { COLLECTIONS, Query, listDocs } from './appwrite'
import { getCourses } from './eunoData'
import { assembleAdminDirectory } from './adminDirectoryModel'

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
  return assembleAdminDirectory(profiles, selections, courses)
}
