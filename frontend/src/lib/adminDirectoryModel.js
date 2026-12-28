export function assembleAdminDirectory(profiles, selections, courses) {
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
