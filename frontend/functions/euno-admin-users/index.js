import { Client, Databases, Query, Storage, Users } from 'node-appwrite'

const ADMIN_EMAIL = (process.env.EUNO_ADMIN_EMAIL || 'ridwanmuhammad2056@gmail.com').trim().toLowerCase()
const DATABASE_ID = process.env.EUNO_DATABASE_ID || 'euno'
const BUCKET_ID = process.env.EUNO_BUCKET_ID || 'euno-files'
const USER_ID_COLLECTIONS = [
  'student_courses',
  'course_requests',
  'progress',
  'learning_sessions',
]
const PAGE_SIZE = 100

function json(data, status = 200) {
  return new Response(JSON.stringify(data), {
    status,
    headers: { 'content-type': 'application/json' },
  })
}

function header(req, name) {
  const target = name.toLowerCase()
  for (const [key, value] of Object.entries(req.headers || {})) {
    if (key.toLowerCase() === target) return value
  }
  return ''
}

function parseBody(req) {
  if (!req.body) return {}
  if (typeof req.body === 'object') return req.body
  try {
    return JSON.parse(req.body)
  } catch {
    return {}
  }
}

function publicUser(user) {
  return {
    $id: user.$id,
    email: user.email || '',
    name: user.name || '',
    status: user.status !== false,
    registration: user.registration || user.$createdAt || '',
    accessedAt: user.accessedAt || '',
    emailVerification: Boolean(user.emailVerification),
    labels: Array.isArray(user.labels) ? user.labels : [],
  }
}

async function listAllUsers(users) {
  const all = []
  let offset = 0
  for (;;) {
    const page = await users.list({
      queries: [Query.limit(PAGE_SIZE), Query.offset(offset)],
      total: true,
    })
    all.push(...page.users)
    if (page.users.length < PAGE_SIZE) return all
    offset += PAGE_SIZE
  }
}

async function getDocumentOrNull(databases, collectionId, documentId) {
  try {
    return await databases.getDocument({
      databaseId: DATABASE_ID,
      collectionId,
      documentId,
    })
  } catch (err) {
    if (err?.code === 404) return null
    throw err
  }
}

async function deleteDocumentIfExists(databases, collectionId, documentId) {
  try {
    await databases.deleteDocument({
      databaseId: DATABASE_ID,
      collectionId,
      documentId,
    })
  } catch (err) {
    if (err?.code !== 404) throw err
  }
}

async function deleteDocumentsByUser(databases, collectionId, userId) {
  for (;;) {
    const result = await databases.listDocuments({
      databaseId: DATABASE_ID,
      collectionId,
      queries: [Query.equal('userId', userId), Query.limit(PAGE_SIZE)],
    })
    if (!result.documents.length) return
    for (const doc of result.documents) {
      await deleteDocumentIfExists(databases, collectionId, doc.$id)
    }
  }
}

async function deleteChatData(databases, userId) {
  for (;;) {
    const sessions = await databases.listDocuments({
      databaseId: DATABASE_ID,
      collectionId: 'chat_sessions',
      queries: [Query.equal('userId', userId), Query.limit(PAGE_SIZE)],
    })
    if (!sessions.documents.length) return
    for (const session of sessions.documents) {
      for (;;) {
        const messages = await databases.listDocuments({
          databaseId: DATABASE_ID,
          collectionId: 'messages',
          queries: [Query.equal('sessionId', session.$id), Query.limit(PAGE_SIZE)],
        })
        if (!messages.documents.length) break
        for (const message of messages.documents) {
          await deleteDocumentIfExists(databases, 'messages', message.$id)
        }
      }
      await deleteDocumentIfExists(databases, 'chat_sessions', session.$id)
    }
  }
}

async function cleanupUserData({ databases, storage, userId, log }) {
  const warnings = []

  let profile = null
  try {
    profile = await getDocumentOrNull(databases, 'student_profiles', userId)
  } catch (err) {
    warnings.push(`Could not read student profile: ${err?.message || err}`)
  }

  if (profile?.avatarFileId) {
    try {
      await storage.deleteFile({ bucketId: BUCKET_ID, fileId: profile.avatarFileId })
    } catch (err) {
      if (err?.code !== 404) warnings.push(`Could not remove avatar file: ${err?.message || err}`)
    }
  }

  for (const collectionId of ['student_profiles', 'users']) {
    try {
      await deleteDocumentIfExists(databases, collectionId, userId)
    } catch (err) {
      warnings.push(`Could not clean up ${collectionId}: ${err?.message || err}`)
    }
  }

  for (const collectionId of USER_ID_COLLECTIONS) {
    try {
      await deleteDocumentsByUser(databases, collectionId, userId)
    } catch (err) {
      warnings.push(`Could not clean up ${collectionId}: ${err?.message || err}`)
    }
  }

  try {
    await deleteChatData(databases, userId)
  } catch (err) {
    warnings.push(`Could not clean up chat data: ${err?.message || err}`)
  }

  if (warnings.length) log(`Cleanup warnings for ${userId}: ${warnings.join(' | ')}`)
  return warnings
}

export default async function main({ req, log, error }) {
  try {
    if (req.method !== 'POST') return json({ error: 'Method not allowed.' }, 405)

    const key = header(req, 'x-appwrite-key')
    const callerId = header(req, 'x-appwrite-user-id')
    if (!key || !callerId) {
      return json({ error: 'Sign in with an admin account to manage users.' }, 401)
    }

    const endpoint =
      process.env.APPWRITE_FUNCTION_API_ENDPOINT ||
      process.env.APPWRITE_ENDPOINT ||
      'https://fra.cloud.appwrite.io/v1'
    const project =
      process.env.APPWRITE_FUNCTION_PROJECT_ID ||
      process.env.APPWRITE_PROJECT_ID ||
      ''

    const client = new Client().setEndpoint(endpoint).setProject(project).setKey(key)
    const users = new Users(client)
    const databases = new Databases(client)
    const storage = new Storage(client)

    let caller
    try {
      caller = await users.get({ userId: callerId })
    } catch (err) {
      log(`Caller verification failed: ${err?.message || err}`)
      return json({ error: 'Could not verify your admin session.' }, 401)
    }
    if ((caller.email || '').trim().toLowerCase() !== ADMIN_EMAIL) {
      return json({ error: 'Admin access required.' }, 403)
    }

    const body = parseBody(req)
    const action = String(body.action || 'list')

    if (action === 'list') {
      const accounts = await listAllUsers(users)
      return json({ users: accounts.map(publicUser), total: accounts.length })
    }

    if (action === 'delete') {
      const targetId = String(body.userId || '').trim()
      if (!targetId || !/^[A-Za-z0-9._-]+$/.test(targetId)) {
        return json({ error: 'A valid user ID is required.' }, 400)
      }
      if (targetId === callerId) {
        return json({ error: 'You cannot delete your own admin account.' }, 403)
      }

      let target = null
      try {
        target = await users.get({ userId: targetId })
      } catch (err) {
        if (err?.code !== 404) throw err
      }
      if (target && (target.email || '').trim().toLowerCase() === ADMIN_EMAIL) {
        return json({ error: 'The admin account cannot be deleted.' }, 403)
      }

      const warnings = await cleanupUserData({ databases, storage, userId: targetId, log })
      if (target) {
        await users.delete({ userId: targetId })
      }

      return json({ deleted: true, userId: targetId, warnings })
    }

    return json({ error: 'Unknown action.' }, 400)
  } catch (err) {
    error(String(err))
    return json({ error: err?.message || 'Admin request failed. Please try again.' }, 500)
  }
}
