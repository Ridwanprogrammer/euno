function normalizeLevel(value) {
  const normalized = String(value || '').toLowerCase().replace(/[\s-]/g, '')
  const match = normalized.match(/^(\d+)(?:l|level|lvl)$/)
  return match ? `${match[1]}l` : normalized
}

function normalizeSemester(value) {
  return String(value || '')
    .toLowerCase()
    .replace(/\b(first|1st)\b/, '1st')
    .replace(/\b(second|2nd)\b/, '2nd')
    .replace(/\b(third|3rd)\b/, '3rd')
    .replace(/[\s-]/g, '')
}

export function getCatalogMatches(courses, level, semester) {
  if (!level || !semester) return []

  const targetLevel = normalizeLevel(level)
  const targetSemester = normalizeSemester(semester)

  return courses.filter((course) =>
    course.is_active !== false &&
    normalizeLevel(course.level) === targetLevel &&
    normalizeSemester(course.semester) === targetSemester
  )
}
