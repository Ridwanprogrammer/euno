function courseLabel(selection, coursesById) {
  const course = coursesById.get(selection.courseId)
  return course ? `${course.code} - ${course.title}` : selection.courseId
}

export function assembleAdminDirectory(authUsers, profiles, selections, courses) {
  const coursesById = new Map((courses || []).map((course) => [course.id, course]))
  const selectionsByUser = new Map()

  for (const selection of selections || []) {
    const selectedCourses = selectionsByUser.get(selection.userId) || []
    selectedCourses.push(courseLabel(selection, coursesById))
    selectionsByUser.set(selection.userId, selectedCourses)
  }

  const profilesById = new Map((profiles || []).map((profile) => [profile.$id, profile]))
  const seen = new Set()
  const rows = []

  for (const account of authUsers || []) {
    const profile = profilesById.get(account.$id) || null
    seen.add(account.$id)
    rows.push({
      $id: account.$id,
      email: profile?.email || account.email || '',
      fullName: profile?.fullName || account.name || '',
      accountName: account.name || '',
      username: profile?.username || '',
      university: profile?.university || '',
      program: profile?.program || profile?.discipline || '',
      discipline: profile?.discipline || profile?.program || '',
      disciplineSlug: profile?.disciplineSlug || '',
      level: profile?.level || '',
      semester: profile?.semester || '',
      avatarFileId: profile?.avatarFileId || '',
      onboardingComplete: profile?.onboardingComplete === true,
      hasProfile: Boolean(profile),
      accountMissing: false,
      emailVerification: Boolean(account.emailVerification),
      labels: Array.isArray(account.labels) ? account.labels : [],
      accountCreatedAt: account.registration || '',
      accessedAt: account.accessedAt || '',
      profileCreatedAt: profile?.$createdAt || '',
      selectedCourses: selectionsByUser.get(account.$id) || [],
    })
  }

  // Keep profile-only rows visible if an account record is missing or the
  // account directory could not be loaded.
  for (const profile of profiles || []) {
    if (seen.has(profile.$id)) continue
    rows.push({
      $id: profile.$id,
      email: profile.email || '',
      fullName: profile.fullName || '',
      accountName: '',
      username: profile.username || '',
      university: profile.university || '',
      program: profile.program || profile.discipline || '',
      discipline: profile.discipline || profile.program || '',
      disciplineSlug: profile.disciplineSlug || '',
      level: profile.level || '',
      semester: profile.semester || '',
      avatarFileId: profile.avatarFileId || '',
      onboardingComplete: profile.onboardingComplete === true,
      hasProfile: true,
      accountMissing: true,
      emailVerification: false,
      labels: [],
      accountCreatedAt: '',
      accessedAt: '',
      profileCreatedAt: profile.$createdAt || '',
      selectedCourses: selectionsByUser.get(profile.$id) || [],
    })
  }

  return rows.sort((a, b) =>
    (a.fullName || a.email || '').localeCompare(b.fullName || b.email || '')
  )
}
