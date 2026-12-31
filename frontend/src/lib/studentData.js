import {
  COLLECTIONS,
  ID,
  Permission,
  Query,
  Role,
  config,
  createDoc,
  deleteDoc,
  getDoc,
  listDocs,
  storage,
  updateDoc,
} from './appwrite'

function isNotFound(error) {
  return error?.code === 404
}

export async function getStudentProfile(userId) {
  try {
    return await getDoc(COLLECTIONS.STUDENT_PROFILES, userId)
  } catch (error) {
    if (isNotFound(error)) return null
    throw error
  }
}

export async function saveStudentProfile(userId, profile) {
  const current = await getStudentProfile(userId)
  const data = {
    fullName: profile.fullName ?? current?.fullName ?? '',
    username: profile.username ?? current?.username ?? '',
    email: profile.email ?? current?.email ?? '',
    university: profile.university ?? current?.university ?? '',
    program: profile.program ?? profile.discipline ?? current?.program ?? '',
    level: profile.level ?? current?.level ?? '',
    semester: profile.semester ?? current?.semester ?? '',
    discipline: profile.discipline ?? current?.discipline ?? '',
    disciplineSlug: profile.disciplineSlug ?? current?.disciplineSlug ?? '',
    avatarFileId: profile.avatarFileId ?? current?.avatarFileId ?? '',
    onboardingComplete: profile.onboardingComplete ?? current?.onboardingComplete ?? true,
  }

  if (current) return updateDoc(COLLECTIONS.STUDENT_PROFILES, userId, data)

  return createDoc(
    COLLECTIONS.STUDENT_PROFILES,
    data,
    userId,
    [Permission.read(Role.user(userId)), Permission.write(Role.user(userId))]
  )
}

export async function getStudentCourseIds(userId) {
  const rows = await listDocs(COLLECTIONS.STUDENT_COURSES, [
    Query.equal('userId', userId),
    Query.limit(100),
  ])
  return rows.map((row) => row.courseId)
}

export async function saveStudentCourses(userId, courseIds) {
  const currentRows = await listDocs(COLLECTIONS.STUDENT_COURSES, [
    Query.equal('userId', userId),
    Query.limit(100),
  ])
  const uniqueIds = [...new Set(courseIds)]
  const selectedIds = new Set(uniqueIds)
  const currentIds = new Set(currentRows.map((row) => row.courseId))

  await Promise.all(
    currentRows
      .filter((row) => !selectedIds.has(row.courseId))
      .map((row) => deleteDoc(COLLECTIONS.STUDENT_COURSES, row.$id))
  )

  await Promise.all(
    uniqueIds
      .filter((courseId) => !currentIds.has(courseId))
      .map((courseId) => createDoc(
        COLLECTIONS.STUDENT_COURSES,
        { userId, courseId },
        undefined,
        [Permission.read(Role.user(userId)), Permission.write(Role.user(userId))]
      ))
  )
}

const AVATAR_MAX_BYTES = 5 * 1024 * 1024
const AVATAR_TYPES = ['image/jpeg', 'image/png', 'image/webp', 'image/gif']

export function validateAvatarFile(file) {
  if (!file) return 'Choose an image to upload.'
  if (!AVATAR_TYPES.includes(file.type)) return 'Use a JPG, PNG, WebP or GIF image.'
  if (file.size > AVATAR_MAX_BYTES) return 'Choose an image smaller than 5 MB.'
  return ''
}

export async function uploadStudentAvatar(userId, file) {
  const validationError = validateAvatarFile(file)
  if (validationError) throw new Error(validationError)

  return storage.createFile({
    bucketId: config.bucketId,
    fileId: ID.unique(),
    file,
    permissions: [
      Permission.read(Role.any()),
      Permission.update(Role.user(userId)),
      Permission.delete(Role.user(userId)),
    ],
  })
}

export async function deleteStudentAvatarFile(fileId) {
  if (!fileId) return
  try {
    await storage.deleteFile({ bucketId: config.bucketId, fileId })
  } catch {
    // Old avatar cleanup is best-effort.
  }
}

export function getAvatarPreviewUrl(fileId, size = 128) {
  if (!fileId) return ''
  try {
    return storage.getFilePreview({
      bucketId: config.bucketId,
      fileId,
      width: size,
      height: size,
      gravity: 'center',
      quality: 80,
    })
  } catch {
    return ''
  }
}
