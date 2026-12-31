/**
 * Euno — Appwrite service layer.
 *
 * This is the single entry point for all backend calls. Configure the project
 * by copying `.env.example` to `.env.local` and filling in the values from the
 * Appwrite console (see APPWRITE_SETUP.md).
 */
import {
  Client,
  Account,
  Databases,
  Storage,
  Realtime,
  Functions,
  Avatars,
  ID,
  Query,
  Permission,
  Role,
} from 'appwrite'
import { Capacitor } from '@capacitor/core'

const ENDPOINT = import.meta.env.VITE_APPWRITE_ENDPOINT || 'https://fra.cloud.appwrite.io/v1'
const PROJECT_ID = import.meta.env.VITE_APPWRITE_PROJECT_ID || 'euno-placeholder'

export const config = {
  endpoint: ENDPOINT,
  projectId: PROJECT_ID,
  databaseId: import.meta.env.VITE_APPWRITE_DATABASE_ID || 'euno',
  bucketId: import.meta.env.VITE_APPWRITE_BUCKET_ID || 'euno-files',
}

export const COLLECTIONS = {
  USERS: 'users',                       // profile doc keyed by Appwrite user $id
  STUDENT_PROFILES: 'student_profiles',
  STUDENT_COURSES: 'student_courses',
  DISCIPLINES: 'disciplines',
  COURSES: 'courses',
  RECOMMENDED_COURSES: 'recommended_courses',
  COURSE_REQUESTS: 'course_requests',
  TOPICS: 'topics',
  PROGRESS: 'progress',                 // UserProgress
  LEARNING_SESSIONS: 'learning_sessions',
  GLOSSARY: 'glossary',
  CHAT_SESSIONS: 'chat_sessions',
  MESSAGES: 'messages',                 // ChatMessage
  AI_USAGE_LOGS: 'ai_usage_logs',
}

/** True once the Appwrite project id is supplied in .env.local */
export const isConfigured = Boolean(import.meta.env.VITE_APPWRITE_PROJECT_ID)

export function isOfflineMode() {
  return localStorage.getItem('euno-offline-session') === 'true'
}

export function assertConfigured() {
  if (!isConfigured) {
    throw new Error(
      '[Euno] Appwrite is not configured. Copy .env.example to .env.local and set VITE_APPWRITE_PROJECT_ID.'
    )
  }
}

export const client = new Client().setEndpoint(ENDPOINT).setProject(PROJECT_ID)

export const account = new Account(client)
export const databases = new Databases(client)
export const storage = new Storage(client)
export const realtime = new Realtime(client)
export const functions = new Functions(client)
export const avatars = new Avatars(client)

export { ID, Query, Permission, Role }

/* ------------------------------------------------------------------ *
 * Reusable helpers — pages should use these instead of raw SDK calls  *
 * ------------------------------------------------------------------ */

export async function listDocs(collectionId, queries = []) {
  assertConfigured()
  const result = await databases.listDocuments({
    databaseId: config.databaseId,
    collectionId,
    queries,
  })
  return result.documents
}

/** List with pagination metadata: { documents, total } */
export async function listDocsPaged(collectionId, queries = []) {
  assertConfigured()
  const result = await databases.listDocuments({
    databaseId: config.databaseId,
    collectionId,
    queries,
    total: true,
  })
  return { documents: result.documents, total: result.total }
}

export async function getDoc(collectionId, documentId) {
  assertConfigured()
  return databases.getDocument({
    databaseId: config.databaseId,
    collectionId,
    documentId,
  })
}

export async function createDoc(collectionId, data, documentId = ID.unique(), permissions) {
  assertConfigured()
  return databases.createDocument({
    databaseId: config.databaseId,
    collectionId,
    documentId,
    data,
    ...(permissions ? { permissions } : {}),
  })
}

export async function updateDoc(collectionId, documentId, data) {
  assertConfigured()
  return databases.updateDocument({
    databaseId: config.databaseId,
    collectionId,
    documentId,
    data,
  })
}

export async function deleteDoc(collectionId, documentId) {
  assertConfigured()
  return databases.deleteDocument({
    databaseId: config.databaseId,
    collectionId,
    documentId,
  })
}

/* ------------------------------------------------------------------ *
 * Auth helpers — for the authStore migration                          *
 * ------------------------------------------------------------------ */

export async function getSessionUser() {
  assertConfigured()
  return account.get()
}

export async function signIn(email, password) {
  assertConfigured()
  return account.createEmailPasswordSession({ email, password })
}

export async function createAccount({ email, password, name }) {
  assertConfigured()
  return account.create({ userId: ID.unique(), email, password, name })
}

export async function signOut() {
  assertConfigured()
  return account.deleteSession({ sessionId: 'current' })
}

export async function updateUserName(name) {
  assertConfigured()
  return account.updateName({ name })
}

export async function changeUserPassword(password, oldPassword) {
  assertConfigured()
  return account.updatePassword({ password, oldPassword })
}

/* ------------------------------------------------------------------ *
 * Email verification & password recovery                              *
 * ------------------------------------------------------------------ */

const authUrl = (path) => {
  const origin = Capacitor.isNativePlatform()
    ? import.meta.env.VITE_MOBILE_AUTH_ORIGIN || 'https://app.euno.software'
    : window.location.origin
  return new URL(path, origin).toString()
}

/** Send a verification email with a link back to /verify-email */
export async function sendEmailVerification() {
  assertConfigured()
  return account.createEmailVerification({ url: authUrl('/verify-email') })
}

/** Complete verification using userId + secret from the email link */
export async function verifyEmail(userId, secret) {
  assertConfigured()
  return account.updateVerification({ userId, secret })
}

/** Send a password reset email with a link back to /reset-password */
export async function requestPasswordReset(email) {
  assertConfigured()
  return account.createRecovery({ email, url: authUrl('/reset-password') })
}

/** Set a new password using userId + secret from the reset email */
export async function resetPassword(userId, secret, password) {
  assertConfigured()
  return account.updateRecovery({ userId, secret, password })
}

/** Subscribe to a collection; returns the unsubscribe function. */
export function subscribeToCollection(collectionId, events, callback) {
  assertConfigured()
  return realtime.subscribe(
    [`databases.${config.databaseId}.collections.${collectionId}.documents`],
    (response) => {
      if (events.includes(response.events[0]?.split('.').pop())) callback(response)
    }
  )
}
