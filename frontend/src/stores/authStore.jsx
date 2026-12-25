import { createContext, useContext, useEffect, useState, useCallback } from 'react'
import {
  COLLECTIONS,
  Permission,
  Role,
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
  getDoc,
  createDoc,
  updateDoc,
  isConfigured,
} from '../lib/appwrite'

const AuthContext = createContext(null)

const OFFLINE_EMAIL = 'build@test.com'
const OFFLINE_PASSWORD = 'test123'
const OFFLINE_KEY = 'euno-offline-session'

export function isOfflineSession() {
  return localStorage.getItem(OFFLINE_KEY) === 'true'
}

/** Normalize an Appwrite account (+ optional profile doc) for the existing UI */
function normalizeUser(account, profile = {}) {
  const email = account.email || ''
  const name = profile.fullName || account.name || account.email?.split('@')[0] || 'Student'
  return {
    ...account,
    full_name: name,
    username: profile.username || name,
    university: profile.university || '',
    department: profile.department || '',
    level: profile.level || '',
    bio: profile.bio || '',
    theme: 'light',
    isAdmin: email === 'ridwanmuhammad2056@gmail.com',
  }
}

export function AuthProvider({ children }) {
  const [user, setUser] = useState(null)
  const [isLoading, setIsLoading] = useState(true)
  const [isAuthenticated, setIsAuthenticated] = useState(false)

  const fetchUser = useCallback(async () => {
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
      try {
        profile = await getDoc(COLLECTIONS.USERS, account.$id)
      } catch {
        // Profile document is optional — older accounts may not have one.
      }
      const normalized = normalizeUser(account, profile)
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
      const isActiveSessionConflict = error?.message
        ?.toLowerCase()
        .includes('creation of a session is prohibited when a session is active')
      if (!isActiveSessionConflict) throw error

      let activeAccount
      try {
        activeAccount = await getSessionUser()
      } catch {
        throw error
      }

      if (activeAccount.email?.toLowerCase() !== cleanEmail.toLowerCase()) throw error
      const activeUser = await fetchUser()
      if (activeUser) return activeUser
      throw error
    }

    const result = await fetchUser()
    return result
  }

  const register = async ({ username, email, password, full_name }) => {
    const cleanEmail = email.trim()
    const account = await createAccount({
      email: cleanEmail,
      password,
      name: full_name?.trim() || username?.trim() || cleanEmail.split('@')[0],
    })

    await signIn(cleanEmail, password)
    let verificationEmailSent = false
    try {
      try {
        await createDoc(
          COLLECTIONS.USERS,
          {
            username: username?.trim() || account.name,
            fullName: account.name,
            email: cleanEmail,
            university: '',
            department: '',
            level: '',
            bio: '',
            theme: 'light',
            preferredCourses: '[]',
            lastActive: new Date().toISOString(),
          },
          account.$id,
          [Permission.read(Role.user(account.$id)), Permission.write(Role.user(account.$id))]
        )
      } catch {
        // Account exists even if profile creation fails.
      }

      try {
        await sendEmailVerification()
        verificationEmailSent = true
      } catch {
        verificationEmailSent = false
      }
    } finally {
      await signOut()
    }

    setUser(null)
    setIsAuthenticated(false)
    return { account, verificationEmailSent }
  }

  const logout = async () => {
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
        ...(data.level !== undefined ? { level: data.level } : {}),
        ...(data.bio !== undefined ? { bio: data.bio } : {}),
      }))
      return fetchUser()
    }

    if (data.full_name && data.full_name !== user?.full_name) {
      await updateUserName({ name: data.full_name })
    }
    if (user?.$id) {
      try {
        await updateDoc(COLLECTIONS.USERS, user.$id, {
          ...(data.username ? { username: data.username } : {}),
          ...(data.university !== undefined ? { university: data.university } : {}),
          ...(data.department !== undefined ? { department: data.department } : {}),
          ...(data.level !== undefined ? { level: data.level } : {}),
          ...(data.bio !== undefined ? { bio: data.bio } : {}),
          ...(data.theme !== undefined ? { theme: data.theme } : {}),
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
    register,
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
