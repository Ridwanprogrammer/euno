import assert from 'node:assert/strict'
import test from 'node:test'
import { getCatalogMatches } from './academicOnboarding.js'

const courses = [
  { id: 'a', level: '200L', semester: '1st Semester' },
  { id: 'b', level: '200 Level', semester: 'First semester' },
  { id: 'c', level: '200L', semester: '2nd Semester' },
  { id: 'd', level: '300L', semester: '1st Semester' },
  { id: 'e', level: '200L', semester: '1st Semester', is_active: false },
]

test('matches catalog courses by normalized level and semester only', () => {
  assert.deepEqual(
    getCatalogMatches(courses, '200 Level', '1st Semester').map(({ id }) => id),
    ['a', 'b']
  )
})

test('returns no suggestions without complete academic selections', () => {
  assert.deepEqual(getCatalogMatches(courses, '200L', ''), [])
})
