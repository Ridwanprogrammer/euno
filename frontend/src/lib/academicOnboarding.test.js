import assert from 'node:assert/strict'
import test from 'node:test'
import {
  getRecommendedCourses,
  hasRecommendedCourses,
  searchCatalogCourses,
} from './academicOnboarding.js'

const courses = [
  { id: 'MTH201', code: 'MTH201', title: 'Mathematical Methods I', level: '200L', semester: '1st Semester', is_active: true },
  { id: 'COS201', code: 'COS201', title: 'Intro to Programming', level: '200 Level', semester: 'First semester', is_active: true },
  { id: 'GST212', code: 'GST212', title: 'Philosophy, Logic and Human Existence', level: '200L', semester: '2nd Semester', is_active: true },
  { id: 'CSC301', code: 'CSC301', title: 'Data Structures', level: '300L', semester: '1st Semester', is_active: true },
  { id: 'OLD101', code: 'OLD101', title: 'Retired Course', level: '100L', semester: '1st Semester', is_active: false },
]

const recommendedRows = [
  { id: 'r1', disciplineId: 'computer-science', level: '200L', semester: '1st Semester', courseId: 'MTH201', order: 2, isActive: true },
  { id: 'r2', disciplineId: 'computer-science', level: '200L', semester: '1st Semester', courseId: 'COS201', order: 1, isActive: true },
  { id: 'r3', disciplineId: 'computer-science', level: '200L', semester: '2nd Semester', courseId: 'GST212', order: 1, isActive: true },
]

test('returns recommended courses for discipline, level and semester in order', () => {
  const result = getRecommendedCourses(courses, recommendedRows, 'computer-science', '200 Level', '1st Semester')
  assert.deepEqual(result.map(({ id }) => id), ['COS201', 'MTH201'])
})

test('does not recommend courses for other disciplines or inactive mappings', () => {
  assert.deepEqual(getRecommendedCourses(courses, recommendedRows, 'physics', '200L', '1st Semester'), [])
  assert.equal(hasRecommendedCourses(recommendedRows, 'physics'), false)
  assert.equal(hasRecommendedCourses(recommendedRows, 'computer-science'), true)
})

test('searchCatalogCourses finds cross-department and carry-over courses regardless of discipline', () => {
  assert.deepEqual(
    searchCatalogCourses(courses, { query: 'mth' }).map(({ id }) => id),
    ['MTH201']
  )
  assert.deepEqual(
    searchCatalogCourses(courses, { level: '200L', semester: '2nd Semester' }).map(({ id }) => id),
    ['GST212']
  )
})

test('searchCatalogCourses excludes inactive courses and supports blank filters', () => {
  const all = searchCatalogCourses(courses, {})
  assert.equal(all.some(({ id }) => id === 'OLD101'), false)
  assert.equal(all.length, 4)
})
