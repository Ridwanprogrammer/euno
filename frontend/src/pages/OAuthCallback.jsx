import { useEffect, useRef } from 'react'
import { useLocation, useNavigate } from 'react-router-dom'
import { Loader2 } from 'lucide-react'
import { useAuth } from '../stores/authStore'
import { clearOAuthState, readOAuthState } from '../lib/appwrite'
import { AuthLayout } from '../components/layout/AuthLayout'

function safeReturnTo(value) {
  return typeof value === 'string' && value.startsWith('/') && !value.startsWith('//')
    ? value
    : '/dashboard'
}

export function OAuthCallback() {
  const location = useLocation()
  const navigate = useNavigate()
  const { refreshUser, logout } = useAuth()
  const logoutRef = useRef(logout)

  useEffect(() => {
    logoutRef.current = logout
  }, [logout])

  useEffect(() => {
    let active = true

    const run = async () => {
      const params = new URLSearchParams(location.search)
      const returnedState = params.get('state')
      const saved = readOAuthState()

      if (!saved || !returnedState || saved.state !== returnedState) {
        // The callback was not started by this browser tab. Drop any session
        // Appwrite may have attached before redirecting back, then reload so
        // the auth provider starts from a clean state.
        clearOAuthState()
        try {
          await logoutRef.current()
        } catch {
          /* no session to clear */
        }
        if (active) window.location.replace('/login?oauth=failed')
        return
      }

      try {
        const user = await refreshUser()
        if (!user) {
          clearOAuthState()
          if (active) navigate('/login?oauth=failed', { replace: true })
          return
        }
        clearOAuthState()
        if (active) navigate(safeReturnTo(saved.returnTo), { replace: true })
      } catch {
        clearOAuthState()
        if (active) navigate('/login?oauth=failed', { replace: true })
      }
    }

    run()
    return () => {
      active = false
    }
  }, [location.search, navigate, refreshUser])

  return (
    <AuthLayout
      title="Signing you in"
      description="Completing Google sign-in. This only takes a moment."
    >
      <div className="auth-oauth-pending" role="status" aria-live="polite">
        <Loader2 size={20} className="animate-spin" aria-hidden="true" />
        <span>Connecting your Euno account…</span>
      </div>
    </AuthLayout>
  )
}
