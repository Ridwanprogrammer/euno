import assert from 'node:assert/strict'
import test from 'node:test'
import { assembleAdminDirectory } from './adminDirectoryModel.js'

test('joins student course selections to course labels and sorts students by name', () => {
  const result = assembleAdminDirectory(
    [
      { $id: 'student-b', fullName: 'Zara', onboardingComplete: true },
      { $id: 'student-a', fullName: 'Amir', onboardingComplete: true },
    ],
    [
      { userId: 'student-a', courseId: 'CSC203' },
      { userId: 'student-a', courseId: 'unknown-course' },
    ],
    [{ id: 'CSC203', code: 'CSC203', title: 'Discrete Structure' }]
  )

  assert.deepEqual(result.map((student) => student.fullName), ['Amir', 'Zara'])
  assert.deepEqual(result[0].selectedCourses, ['CSC203 · Discrete Structure', 'unknown-course'])
  assert.deepEqual(result[1].selectedCourses, [])
})
