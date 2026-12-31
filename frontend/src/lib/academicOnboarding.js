export function normalizeLevel(value) {
  const normalized = String(value || '').toLowerCase().replace(/[\s-]/g, '')
  const match = normalized.match(/^(\d+)(?:l|level|lvl)$/)
  return match ? `${match[1]}l` : normalized
}

export function normalizeSemester(value) {
  return String(value || '')
    .toLowerCase()
    .replace(/\b(first|1st)\b/, '1st')
    .replace(/\b(second|2nd)\b/, '2nd')
    .replace(/\b(third|3rd)\b/, '3rd')
    .replace(/[\s-]/g, '')
}

export function normalizeRecommended(row) {
  if (!row) return null
  return {
    id: row.$id,
    disciplineId: row.disciplineId || '',
    level: row.level || '',
    semester: row.semester || '',
    courseId: row.courseId || '',
    order: row.order ?? 0,
    isActive: row.isActive !== false,
  }
}

export function normalizeCatalogCourse(doc) {
  if (!doc) return null
  return {
    id: doc.$id,
    code: doc.code || doc.$id || '',
    title: doc.title || '',
    description: doc.description || '',
    level: doc.level || '',
    semester: doc.semester || '',
    credits: doc.credits ?? 3,
    order: doc.order ?? 0,
    is_active: doc.isActive !== false,
  }
}

/**
 * Courses recommended for a discipline + level + semester.
 * Mapping rows reference courses by course code/courseId.
 */
export function getRecommendedCourses(courses, recommendedRows, disciplineSlug, level, semester) {
  if (!disciplineSlug || !level || !semester) return []
  const targetLevel = normalizeLevel(level)
  const targetSemester = normalizeSemester(semester)
  const activeCourses = (courses || []).filter((course) => course.is_active !== false)

  const byId = new Map()
  activeCourses.forEach((course) => {
    if (course.id) byId.set(String(course.id), course)
    if (course.code) byId.set(String(course.code).toLowerCase(), course)
  })

  const seen = new Set()
  const matches = []
  ;(recommendedRows || [])
    .filter((row) => row.isActive !== false)
    .filter((row) => row.disciplineId === disciplineSlug)
    .filter((row) => normalizeLevel(row.level) === targetLevel)
    .filter((row) => normalizeSemester(row.semester) === targetSemester)
    .sort((a, b) => (a.order ?? 0) - (b.order ?? 0))
    .forEach((row) => {
      const course = byId.get(String(row.courseId)) || byId.get(String(row.courseId).toLowerCase())
      if (!course) return
      const key = course.id || course.code
      if (seen.has(key)) return
      seen.add(key)
      matches.push(course)
    })
  return matches
}

export function hasRecommendedCourses(recommendedRows, disciplineSlug) {
  if (!disciplineSlug) return false
  return (recommendedRows || []).some(
    (row) => row.isActive !== false && row.disciplineId === disciplineSlug
  )
}

/**
 * Search/browse the full catalog (including carry-over or cross-department courses).
 * All filters are optional; query matches code, title or description.
 */
export function searchCatalogCourses(courses, { query = '', level = '', semester = '' } = {}) {
  const term = String(query || '').trim().toLowerCase()
  const targetLevel = level ? normalizeLevel(level) : ''
  const targetSemester = semester ? normalizeSemester(semester) : ''

  return (courses || [])
    .filter((course) => course.is_active !== false)
    .filter((course) => {
      if (targetLevel && normalizeLevel(course.level) !== targetLevel) return false
      if (targetSemester && normalizeSemester(course.semester) !== targetSemester) return false
      if (!term) return true
      return (
        String(course.code || '').toLowerCase().includes(term) ||
        String(course.title || '').toLowerCase().includes(term) ||
        String(course.description || '').toLowerCase().includes(term)
      )
    })
    .sort((a, b) => {
      const levelDiff = normalizeLevel(a.level).localeCompare(normalizeLevel(b.level))
      if (levelDiff !== 0) return levelDiff
      const codeDiff = String(a.code || '').localeCompare(String(b.code || ''))
      return codeDiff
    })
}

export function isCatalogCourseInList(course, list) {
  return (list || []).some((item) => item === course.id || item === course.code)
}
