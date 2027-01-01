import { useState } from 'react'
import { Loader2 } from 'lucide-react'
import { useAuth } from '../stores/authStore'
import { isNetworkFailure } from '../lib/authRecovery'

export function GoogleSignInButton({ returnTo = '/dashboard' }) {
  const { loginWithGoogle, isConfigured } = useAuth()
  const [error, setError] = useState('')
  const [isLoading, setIsLoading] = useState(false)

  if (!isConfigured) return null

  const handleClick = async () => {
    setError('')
    setIsLoading(true)
    try {
      await loginWithGoogle({ returnTo })
    } catch (err) {
      setIsLoading(false)
      setError(
        isNetworkFailure(err)
          ? 'The connection was interrupted. Check your internet and try again.'
          : err?.message || 'Could not start Google sign-in. Please try again.'
      )
    }
  }

  return (
    <div className="auth-social">
      <button
        type="button"
        className="auth-google-btn"
        onClick={handleClick}
        disabled={isLoading}
        aria-busy={isLoading}
      >
        {isLoading ? (
          <Loader2 size={18} className="animate-spin" aria-hidden="true" />
        ) : (
          <span className="auth-google-icon" aria-hidden="true" />
        )}
        <span>{isLoading ? 'Opening Google…' : 'Continue with Google'}</span>
      </button>
      {error && (
        <p className="auth-social-error" role="alert">
          {error}
        </p>
      )}
      <div className="auth-divider" aria-hidden="true">
        <span>OR</span>
      </div>
    </div>
  )
}
