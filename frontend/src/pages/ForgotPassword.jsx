import { useState } from 'react'
import { NavLink } from 'react-router-dom'
import { Button } from '../components/ui/Button'
import { Input } from '../components/ui/Input'
import { AuthLayout } from '../components/layout/AuthLayout'
import { ArrowLeft, CheckCircle, Mail } from 'lucide-react'
import { useAuth } from '../stores/authStore'

export function ForgotPassword() {
  const { requestPasswordReset } = useAuth()
  const [email, setEmail] = useState('')
  const [error, setError] = useState('')
  const [sent, setSent] = useState(false)
  const [isLoading, setIsLoading] = useState(false)

  const handleSubmit = async (e) => {
    e.preventDefault()
    setError('')
    setIsLoading(true)
    try {
      await requestPasswordReset(email.trim())
      setSent(true)
    } catch (err) {
      setError(err.message || 'Could not send the reset email. Please try again.')
    } finally {
      setIsLoading(false)
    }
  }

  return (
    <AuthLayout
      title="Reset your password"
      description="We’ll email you a secure link to choose a new password."
    >
      {sent ? (
            <div className="space-y-5 text-center">
              <div className="p-4 bg-cyan-500/10 border border-cyan-500/20 rounded-lg text-cyan-300 text-sm">
                <CheckCircle size={22} className="mx-auto mb-2" aria-hidden="true" />
                If an account exists for <strong>{email}</strong>, a reset link is on its way.
                Check your inbox and spam folder.
              </div>
              <NavLink to="/login" className="text-cyan-400 hover:text-cyan-300 text-sm inline-flex items-center gap-2">
                <ArrowLeft size={16} /> Back to sign in
              </NavLink>
            </div>
          ) : (
            <form onSubmit={handleSubmit} className="auth-form">
              {error && (
                <div className="p-3 bg-rose-500/10 border border-rose-500/20 rounded-lg text-rose-400 text-sm">
                  {error}
                </div>
              )}
              <Input
                label="Email"
                name="email"
                type="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                placeholder="you@example.com"
                leftIcon={<Mail size={18} />}
                required
                autoComplete="email"
                fullWidth
              />
              <Button type="submit" variant="primary" fullWidth loading={isLoading}>
                Send reset link
              </Button>
              <div className="text-center">
                <NavLink to="/login" className="text-slate-400 hover:text-cyan-300 text-sm inline-flex items-center gap-2">
                  <ArrowLeft size={16} /> Back to sign in
                </NavLink>
              </div>
            </form>
      )}
    </AuthLayout>
  )
}
