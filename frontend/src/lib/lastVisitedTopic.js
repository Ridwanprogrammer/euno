const LEGACY_KEY = 'sf_last_visited_topic'
const KEY_PREFIX = 'sf_last_visited_topic:'

function storageKey(userId) {
  return `${KEY_PREFIX}${userId}`
}

export function saveLastVisitedTopic(userId, entry) {
  if (!userId || !entry?.courseCode || !entry?.topicId || !entry?.topicTitle) return
  try {
    localStorage.setItem(
      storageKey(userId),
      JSON.stringify({
        userId,
        courseCode: entry.courseCode,
        courseTitle: entry.courseTitle || '',
        topicId: entry.topicId,
        topicTitle: entry.topicTitle,
        timestamp: Date.now(),
      })
    )
    // Earlier builds stored one unscoped entry for the whole browser. Drop it
    // so another account on this device cannot inherit it.
    localStorage.removeItem(LEGACY_KEY)
  } catch {
    /* ignore storage errors */
  }
}

export function getLastVisitedTopic(userId) {
  if (!userId) return null
  try {
    const raw = localStorage.getItem(storageKey(userId))
    if (!raw) return null
    const parsed = JSON.parse(raw)
    if (!parsed || parsed.userId !== userId) return null
    if (!parsed.courseCode || !parsed.topicId || !parsed.topicTitle) return null
    return parsed
  } catch {
    return null
  }
}

export function clearLastVisitedTopic(userId) {
  try {
    if (userId) localStorage.removeItem(storageKey(userId))
    localStorage.removeItem(LEGACY_KEY)
  } catch {
    /* ignore storage errors */
  }
}

export function clearLegacyLastVisitedTopic() {
  try {
    localStorage.removeItem(LEGACY_KEY)
  } catch {
    /* ignore storage errors */
  }
}
