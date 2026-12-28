export const APPWRITE_NAME_MAX_LENGTH = 128

export function getAccountNameError(name) {
  const cleanName = typeof name === 'string' ? name.trim() : ''
  if (!cleanName) return 'Enter your full name.'
  if (cleanName.length > APPWRITE_NAME_MAX_LENGTH) {
    return `Full name must be ${APPWRITE_NAME_MAX_LENGTH} characters or fewer.`
  }
  return ''
}
