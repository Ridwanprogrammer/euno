import {
  COLLECTIONS,
  Permission,
  Query,
  Role,
  createDoc,
  deleteDoc,
  getDoc,
  listDocs,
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
    fullName: profile.fullName,
    username: profile.username,
    email: profile.email,
    university: profile.university,
    program: profile.program,
    level: profile.level,
    semester: profile.semester,
    onboardingComplete: true,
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
  const selectedIds = new Set(courseIds)
  const currentIds = new Set(currentRows.map((row) => row.courseId))

  await Promise.all(
    currentRows
      .filter((row) => !selectedIds.has(row.courseId))
      .map((row) => deleteDoc(COLLECTIONS.STUDENT_COURSES, row.$id))
  )

  await Promise.all(
    courseIds
      .filter((courseId) => !currentIds.has(courseId))
      .map((courseId) => createDoc(
        COLLECTIONS.STUDENT_COURSES,
        { userId, courseId },
        undefined,
        [Permission.read(Role.user(userId)), Permission.write(Role.user(userId))]
      ))
  )
}
