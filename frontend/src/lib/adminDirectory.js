import { COLLECTIONS, Query, functions, listDocs } from './appwrite'
import { getCourses } from './eunoData'
import { assembleAdminDirectory } from './adminDirectoryModel'

const ADMIN_FUNCTION_ID = import.meta.env.VITE_APPWRITE_ADMIN_FUNCTION_ID || 'euno-admin-users'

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

async function callAdminUsersFunction(action, payload = {}) {
  const execution = await functions.createExecution({
    functionId: ADMIN_FUNCTION_ID,
    body: JSON.stringify({ action, ...payload }),
    async: false,
  })

  const raw = execution.response ?? execution.responseBody ?? ''
  let result = {}
  try {
    result = typeof raw === 'string' ? JSON.parse(raw || '{}') : (raw || {})
  } catch {
    result = {}
  }

  const status = execution.status || ''
  const statusCode = Number(execution.statusCode || 0)
  if (status === 'failed' || status === 'error' || statusCode >= 400 || result.error) {
    throw new Error(result.error || `Admin service returned ${statusCode || status || 'an error'}.`)
  }
  return result
}

export async function listAllAuthUsers() {
  const result = await callAdminUsersFunction('list')
  return Array.isArray(result.users) ? result.users : []
}

export async function deleteAdminUser(userId) {
  return callAdminUsersFunction('delete', { userId })
}

export async function getAdminDirectory() {
  const [profiles, selections, courses] = await Promise.all([
    listAllDocuments(COLLECTIONS.STUDENT_PROFILES),
    listAllDocuments(COLLECTIONS.STUDENT_COURSES),
    getCourses(),
  ])

  let authUsers = []
  let accountsError = ''
  try {
    authUsers = await listAllAuthUsers()
  } catch (error) {
    accountsError = error?.message || 'Could not load all registered accounts.'
  }

  return {
    users: assembleAdminDirectory(authUsers, profiles, selections, courses),
    accountsError,
  }
}
