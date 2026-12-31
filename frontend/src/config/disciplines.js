// BSc disciplines in the Faculty of Science offered in onboarding.
// Only Computer Science currently has recommended courses in the catalog.
export const FACULTY_OF_SCIENCE_DISCIPLINES = [
  { name: 'Computer Science', slug: 'computer-science' },
  { name: 'Mathematics', slug: 'mathematics' },
  { name: 'Statistics', slug: 'statistics' },
  { name: 'Physics', slug: 'physics' },
  { name: 'Chemistry', slug: 'chemistry' },
  { name: 'Industrial Chemistry', slug: 'industrial-chemistry' },
  { name: 'Biochemistry', slug: 'biochemistry' },
  { name: 'Microbiology', slug: 'microbiology' },
  { name: 'Biology', slug: 'biology' },
  { name: 'Geology', slug: 'geology' },
  { name: 'Biotechnology', slug: 'biotechnology' },
  { name: 'Science Laboratory Technology', slug: 'science-laboratory-technology' },
]

export const ONBOARDING_LEVELS = ['100L', '200L', '300L', '400L']
export const ONBOARDING_SEMESTERS = ['1st Semester', '2nd Semester']

export function findDisciplineBySlug(slug) {
  return FACULTY_OF_SCIENCE_DISCIPLINES.find((discipline) => discipline.slug === slug) || null
}

export function findDisciplineByName(name) {
  const normalized = String(name || '').trim().toLowerCase()
  return FACULTY_OF_SCIENCE_DISCIPLINES.find((discipline) => discipline.name.toLowerCase() === normalized) || null
}
