import assert from 'node:assert/strict'
import test from 'node:test'
import { assembleAdminDirectory } from './adminDirectoryModel.js'

test('joins student course selections to course labels and sorts students by name', () => {
  const result = assembleAdminDirectory(
    [
      { $id: 'student-a', email: 'amir@example.com', name: 'Amir', registration: '2027-01-01T00:00:00.000Z' },
      { $id: 'student-b', email: 'zara@example.com', name: 'Zara', registration: '2027-01-02T00:00:00.000Z' },
    ],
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
  assert.deepEqual(result[0].selectedCourses, ['CSC203 - Discrete Structure', 'unknown-course'])
  assert.deepEqual(result[1].selectedCourses, [])
})

test('includes accounts that have not onboarded yet', () => {
  const result = assembleAdminDirectory(
    [
      { $id: 'new-account', email: 'new@example.com', name: 'New Student', registration: '2027-01-02T00:00:00.000Z' },
      { $id: 'old-account', email: 'old@example.com', name: 'Old Student', registration: '2027-01-01T00:00:00.000Z' },
    ],
    [{ $id: 'old-account', fullName: 'Old Student', onboardingComplete: true, email: 'old@example.com' }],
    [],
    []
  )

  assert.equal(result.length, 2)
  const newUser = result.find((user) => user.$id === 'new-account')
  assert.equal(newUser.email, 'new@example.com')
  assert.equal(newUser.fullName, 'New Student')
  assert.equal(newUser.onboardingComplete, false)
  assert.equal(newUser.hasProfile, false)
})

test('keeps profile-only records when an account row is missing', () => {
  const result = assembleAdminDirectory(
    [],
    [{ $id: 'profile-only', fullName: 'Profile Only', email: 'profile@example.com', onboardingComplete: true }],
    [],
    []
  )

  assert.equal(result.length, 1)
  assert.equal(result[0].accountMissing, true)
  assert.equal(result[0].onboardingComplete, true)
})
