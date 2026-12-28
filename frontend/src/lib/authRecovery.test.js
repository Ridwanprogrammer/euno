import assert from 'node:assert/strict'
import test from 'node:test'
import {
  isAccountAlreadyExists,
  isActiveSessionConflict,
  isNetworkFailure,
  recoverMatchingSession,
} from './authRecovery.js'

test('recognizes ambiguous network failures and active-session conflicts', () => {
  assert.equal(isNetworkFailure(new TypeError('Failed to fetch')), true)
  assert.equal(isNetworkFailure({ message: 'Network request failed' }), true)
  assert.equal(isActiveSessionConflict({
    message: 'Creation of a session is prohibited when a session is active',
  }), true)
  assert.equal(isNetworkFailure({ code: 401, message: 'Invalid credentials' }), false)
})

test('recognizes an existing account response', () => {
  assert.equal(isAccountAlreadyExists({ code: 409 }), true)
  assert.equal(isAccountAlreadyExists({ type: 'user_already_exists' }), true)
  assert.equal(isAccountAlreadyExists({ code: 401 }), false)
})

test('recovers only when the verified active session matches the submitted email', async () => {
  const originalError = new TypeError('Failed to fetch')
  const recoveredUser = { $id: 'matching-user', email: 'student@example.com' }
  const result = await recoverMatchingSession(
    originalError,
    ' Student@Example.com ',
    async () => ({ email: 'student@example.com' }),
    async () => recoveredUser
  )

  assert.equal(result, recoveredUser)
  await assert.rejects(
    recoverMatchingSession(
      originalError,
      'student@example.com',
      async () => ({ email: 'someone-else@example.com' }),
      async () => recoveredUser
    ),
    (error) => error === originalError
  )
})

test('preserves the original sign-in error when no active session can be verified', async () => {
  const originalError = new TypeError('Failed to fetch')

  await assert.rejects(
    recoverMatchingSession(originalError, 'student@example.com', async () => {
      throw new Error('Session lookup failed')
    }, async () => null),
    (error) => error === originalError
  )
})
