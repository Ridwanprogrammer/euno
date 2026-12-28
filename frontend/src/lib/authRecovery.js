export function isNetworkFailure(error) {
  return error instanceof TypeError
    || error?.code === 0
    || /failed to fetch|network error|network request|timed out|timeout|connection reset/i.test(error?.message || '')
}

export function isActiveSessionConflict(error) {
  return error?.message
    ?.toLowerCase()
    .includes('creation of a session is prohibited when a session is active')
}

export function isAccountAlreadyExists(error) {
  return error?.code === 409 || error?.type === 'user_already_exists'
}

export async function recoverMatchingSession(error, email, getSessionUser, fetchUser) {
  if (!isActiveSessionConflict(error) && !isNetworkFailure(error)) throw error

  let activeAccount
  try {
    activeAccount = await getSessionUser()
  } catch {
    throw error
  }

  if (activeAccount.email?.toLowerCase() !== email.trim().toLowerCase()) throw error

  const activeUser = await fetchUser()
  if (activeUser) return activeUser
  throw error
}
