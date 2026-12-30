import { useEffect, useState } from 'react'
import { NavLink, useSearchParams } from 'react-router-dom'
import { Button } from '../components/ui/Button'
import { AuthLayout } from '../components/layout/AuthLayout'
import { AlertCircle, CheckCircle, Loader2, Mail } from 'lucide-react'
import { useAuth } from '../stores/authStore'

export function VerifyEmail() {
  const [params] = useSearchParams()
  const { verifyEmail, sendVerification, user, refreshUser } = useAuth()
  const userId = params.get('userId')
  const secret = params.get('secret')
  const [status, setStatus] = useState(userId && secret ? 'verifying' : 'idle')
  const [message, setMessage] = useState('')
  const [resendMessage, setResendMessage] = useState('')

  useEffect(() => {
    if (!userId || !secret) return
    let active = true
    ;(async () => {
      try {
        await verifyEmail(userId, secret)
        await refreshUser()
        if (active) setStatus('verified')
      } catch (err) {
        if (active) {
          setStatus('error')
          setMessage(err.message || 'This verification link is invalid or has expired.')
        }
      }
    })()
    return () => { active = false }
  }, [userId, secret, verifyEmail, refreshUser])

  const handleResend = async () => {
    setResendMessage('')
    try {
      await sendVerification()
      setResendMessage('A fresh verification email has been sent. Check your inbox.')
    } catch (err) {
      setResendMessage(err.message || 'Could not send the email. Please try again.')
    }
  }

  return (
    <AuthLayout title="Verify your email" description="Finish setting up your Euno account.">
      {status === 'verifying' && (
            <div className="flex flex-col items-center gap-3 text-slate-300">
              <Loader2 size={32} className="animate-spin text-cyan-400" />
              <span>Verifying your email…</span>
            </div>
          )}

          {status === 'verified' && (
            <div className="space-y-5 text-center">
              <div className="p-4 bg-cyan-500/10 border border-cyan-500/20 rounded-lg text-cyan-300 text-sm">
                <CheckCircle size={22} className="mx-auto mb-2" aria-hidden="true" />
                Your email is verified. You're all set!
              </div>
              <NavLink
                to={user ? '/dashboard' : '/login'}
                className="block w-full py-3 rounded-lg bg-cyan-500 hover:bg-cyan-400 text-slate-950 font-semibold"
              >
                {user ? 'Go to dashboard' : 'Sign in'}
              </NavLink>
            </div>
          )}

          {status === 'error' && (
            <div className="space-y-5">
              <div className="p-3 bg-rose-500/10 border border-rose-500/20 rounded-lg text-rose-300 text-sm flex gap-2">
                <AlertCircle size={18} className="shrink-0" /> {message}
              </div>
              <Button onClick={handleResend} variant="primary" fullWidth>
                <Mail size={16} className="mr-2" /> Send a new verification email
              </Button>
              {resendMessage && <p className="text-cyan-300 text-sm text-center">{resendMessage}</p>}
            </div>
          )}

          {status === 'idle' && (
            <div className="space-y-5 text-center">
              <p className="text-slate-300 text-sm">
                {user?.email ? (
                  <>We sent a verification link to <strong>{user.email}</strong>.</>
                ) : (
                  'Open the verification link from your email to finish sign-up.'
                )}
              </p>
              {user && (
                <Button onClick={handleResend} variant="primary" fullWidth>
                  <Mail size={16} className="mr-2" /> Resend verification email
                </Button>
              )}
              {resendMessage && <p className="text-cyan-300 text-sm">{resendMessage}</p>}
              <NavLink to="/login" className="text-slate-400 hover:text-cyan-300 text-sm">
                Back to sign in
              </NavLink>
            </div>
      )}
    </AuthLayout>
  )
}
