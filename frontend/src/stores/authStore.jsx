import { createContext, useContext, useEffect, useState, useCallback } from 'react'
import {
  COLLECTIONS,
  createAccount,
  getSessionUser,
  signIn,
  signOut,
  updateUserName,
  changeUserPassword,
  sendEmailVerification,
  verifyEmail,
  requestPasswordReset,
  resetPassword,
  startGoogleOAuth,
  getDoc,
  updateDoc,
  isConfigured,
} from '../lib/appwrite'
import { getStudentProfile, saveStudentCourses, saveStudentProfile } from '../lib/studentData'
import {
  isAccountAlreadyExists,
  isNetworkFailure,
  recoverMatchingSession,
} from '../lib/authRecovery'
import { getAccountNameError } from '../lib/accountName'
import { clearLastVisitedTopic, clearLegacyLastVisitedTopic } from '../lib/lastVisitedTopic'

const AuthContext = createContext(null)

const OFFLINE_EMAIL = 'build@test.com'
const OFFLINE_PASSWORD = 'test123'
const OFFLINE_KEY = 'euno-offline-session'

export function isOfflineSession() {
  return localStorage.getItem(OFFLINE_KEY) === 'true'
}

/** Normalize an Appwrite account (+ optional profile doc) for the existing UI */
function normalizeUser(account, profile = {}, studentProfile = {}) {
  const email = account.email || ''
  const name = studentProfile.fullName || profile.fullName || account.name || account.email?.split('@')[0] || 'Student'
  return {
    ...account,
    full_name: name,
    username: studentProfile.username || profile.username || name,
    university: studentProfile.university || profile.university || '',
    department: studentProfile.program || profile.department || '',
    program: studentProfile.program || profile.department || '',
    discipline: studentProfile.discipline || studentProfile.program || '',
    disciplineSlug: studentProfile.disciplineSlug || '',
    avatarFileId: studentProfile.avatarFileId || '',
    level: studentProfile.level || profile.level || '',
    semester: studentProfile.semester || '',
    onboardingComplete: studentProfile.onboardingComplete === true || isOfflineSession(),
    bio: profile.bio || '',
    theme: 'light',
    isAdmin: email.toLowerCase() === 'ridwanmuhammad2056@gmail.com',
  }
}

export function AuthProvider({ children }) {
  const [user, setUser] = useState(null)
  const [isLoading, setIsLoading] = useState(true)
  const [isAuthenticated, setIsAuthenticated] = useState(false)

  const fetchUser = useCallback(async () => {
    clearLegacyLastVisitedTopic()
    if (isOfflineSession()) {
      const offlineUser = normalizeUser({
        $id: 'offline-demo-user',
        email: OFFLINE_EMAIL,
        name: 'Demo Designer',
        emailVerification: true,
      }, {
        fullName: 'Demo Designer',
        username: 'demo-designer',
        university: 'Euno Demo',
        onboardingComplete: true,
      })
      setUser(offlineUser)
      setIsAuthenticated(true)
      setIsLoading(false)
      return offlineUser
    }

    if (!isConfigured) {
      setIsLoading(false)
      setIsAuthenticated(false)
      return null
    }

    try {
      const account = await getSessionUser()
      let profile = {}
      let studentProfile = null
      try {
        profile = await getDoc(COLLECTIONS.USERS, account.$id)
      } catch {
        // Profile document is optional — older accounts may not have one.
      }
      studentProfile = await getStudentProfile(account.$id)
      const normalized = normalizeUser(account, profile, studentProfile || {})
      setUser(normalized)
      setIsAuthenticated(true)
      return normalized
    } catch {
      setUser(null)
      setIsAuthenticated(false)
      return null
    } finally {
      setIsLoading(false)
    }
  }, [])

  useEffect(() => {
    fetchUser()
  }, [fetchUser])

  const login = async (email, password) => {
    if (email.trim().toLowerCase() === OFFLINE_EMAIL && password === OFFLINE_PASSWORD) {
      localStorage.setItem(OFFLINE_KEY, 'true')
      const result = await fetchUser()
      return result
    }

    const cleanEmail = email.trim()
    try {
      await signIn(cleanEmail, password)
    } catch (error) {
      return recoverMatchingSession(error, cleanEmail, getSessionUser, fetchUser)
    }

    const result = await fetchUser()
    if (!result) throw new Error('You are signed in, but Euno could not load your account. Please try again.')
    return result
  }

  const loginWithGoogle = async ({ returnTo = '/dashboard' } = {}) => {
    if (isOfflineSession()) {
      clearLastVisitedTopic(user?.$id)
      localStorage.removeItem(OFFLINE_KEY)
      setUser(null)
      setIsAuthenticated(false)
    }
    startGoogleOAuth({ returnTo })
  }

  const register = async ({ email, password }) => {
    const cleanEmail = email.trim()
    const accountDetails = {
      email: cleanEmail,
      password,
      name: cleanEmail.split('@')[0],
    }
    let account

    try {
      account = await createAccount(accountDetails)
    } catch (error) {
      if (isNetworkFailure(error)) {
        try {
          account = await createAccount(accountDetails)
        } catch (retryError) {
          if (!isAccountAlreadyExists(retryError)) throw retryError
        }
      } else if (!isAccountAlreadyExists(error)) {
        throw error
      }
    }

    let sessionUser
    try {
      await signIn(cleanEmail, password)
    } catch (error) {
      sessionUser = await recoverMatchingSession(error, cleanEmail, getSessionUser, fetchUser)
    }
    if (account) {
      setUser(normalizeUser(account))
    } else {
      const existingUser = sessionUser || await fetchUser()
      if (!existingUser) {
        throw new Error('You are signed in, but Euno could not load your account. Please try again.')
      }
      setUser(existingUser)
      return existingUser
    }
    setIsAuthenticated(true)
    return account
  }

  const completeOnboarding = async ({ profile, courseIds }) => {
    if (!user?.$id) throw new Error('Sign in before saving onboarding details.')
    const fullName = profile.full_name?.trim()
    const nameError = getAccountNameError(fullName)
    if (nameError) throw new Error(nameError)

    await saveStudentCourses(user.$id, courseIds)
    if (fullName !== user.full_name) {
      await updateUserName(fullName)
    }
    await saveStudentProfile(user.$id, {
      fullName,
      username: profile.username,
      email: user.email,
      university: profile.university || '',
      program: profile.program || profile.discipline || '',
      discipline: profile.discipline || '',
      disciplineSlug: profile.disciplineSlug || '',
      level: profile.level,
      semester: profile.semester,
      onboardingComplete: true,
    })
    return fetchUser()
  }

  const logout = async () => {
    clearLastVisitedTopic(user?.$id)
    if (isOfflineSession()) {
      localStorage.removeItem(OFFLINE_KEY)
      setUser(null)
      setIsAuthenticated(false)
      return
    }

    try {
      await signOut()
    } finally {
      setUser(null)
      setIsAuthenticated(false)
    }
  }

  const updateProfile = async (data) => {
    if (isOfflineSession()) {
      setUser((current) => ({
        ...(current || {}),
        ...((data.full_name || data.username) ? {
          full_name: data.full_name || data.username || current?.full_name,
          username: data.username || data.full_name || current?.username,
        } : {}),
        ...(data.university !== undefined ? { university: data.university } : {}),
        ...(data.department !== undefined ? { department: data.department } : {}),
        ...(data.program !== undefined ? { program: data.program, department: data.program } : {}),
        ...(data.discipline !== undefined ? { discipline: data.discipline } : {}),
        ...(data.disciplineSlug !== undefined ? { disciplineSlug: data.disciplineSlug } : {}),
        ...(data.avatarFileId !== undefined ? { avatarFileId: data.avatarFileId } : {}),
        ...(data.level !== undefined ? { level: data.level } : {}),
        ...(data.semester !== undefined ? { semester: data.semester } : {}),
        ...(data.bio !== undefined ? { bio: data.bio } : {}),
      }))
      return fetchUser()
    }

    if (data.full_name && data.full_name !== user?.full_name) {
      await updateUserName(data.full_name)
    }
    if (user?.$id && user.onboardingComplete) {
      await saveStudentProfile(user.$id, {
        fullName: data.full_name ?? user.full_name,
        username: data.username ?? user.username,
        email: user.email,
        university: data.university ?? user.university,
        program: data.program ?? data.discipline ?? user.program,
        discipline: data.discipline ?? user.discipline,
        disciplineSlug: data.disciplineSlug ?? user.disciplineSlug,
        avatarFileId: data.avatarFileId ?? user.avatarFileId,
        level: data.level ?? user.level,
        semester: data.semester ?? user.semester,
      })
    }
    if (user?.$id) {
      const legacyProfileData = user.onboardingComplete
        ? {
            ...(data.bio !== undefined ? { bio: data.bio } : {}),
            ...(data.theme !== undefined ? { theme: data.theme } : {}),
          }
        : {
            ...(data.username ? { username: data.username } : {}),
            ...(data.university !== undefined ? { university: data.university } : {}),
            ...(data.department !== undefined ? { department: data.department } : {}),
            ...(data.level !== undefined ? { level: data.level } : {}),
            ...(data.bio !== undefined ? { bio: data.bio } : {}),
            ...(data.theme !== undefined ? { theme: data.theme } : {}),
          }
      try {
        await updateDoc(COLLECTIONS.USERS, user.$id, {
          ...legacyProfileData,
          lastActive: new Date().toISOString(),
        })
      } catch {
        // Keep the account update even if the profile doc is missing.
      }
    }
    return fetchUser()
  }

  const changePassword = async (currentPassword, newPassword) => {
    return changeUserPassword(newPassword, currentPassword)
  }

  const value = {
    user,
    isAuthenticated,
    isLoading,
    isConfigured,
    login,
    loginWithGoogle,
    register,
    completeOnboarding,
    logout,
    updateProfile,
    changePassword,
    requestPasswordReset,
    resetPassword,
    verifyEmail,
    sendVerification: sendEmailVerification,
    refreshUser: fetchUser,
  }

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>
}

export function useAuth() {
  const context = useContext(AuthContext)
  if (!context) {
    throw new Error('useAuth must be used within an AuthProvider')
  }
  return context
}
