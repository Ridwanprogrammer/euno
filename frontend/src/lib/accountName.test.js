import assert from 'node:assert/strict'
import test from 'node:test'
import { getAccountNameError } from './accountName.js'

test('requires a non-empty account name within Appwrite limits', () => {
  assert.equal(getAccountNameError('  '), 'Enter your full name.')
  assert.equal(getAccountNameError('A'.repeat(128)), '')
  assert.equal(
    getAccountNameError('A'.repeat(129)),
    'Full name must be 128 characters or fewer.'
  )
})
