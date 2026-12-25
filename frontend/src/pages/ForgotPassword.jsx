import { useState } from 'react'
import { NavLink } from 'react-router-dom'
import { Card } from '../components/ui/Card'
import { Button } from '../components/ui/Button'
import { Input } from '../components/ui/Input'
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
    <div
      className="min-h-screen flex items-center justify-center p-4 bg-cover bg-center bg-fixed"
      style={{
        backgroundImage:
          "linear-gradient(135deg, rgba(6,16,28,0.72), rgba(10,23,41,0.58)), url('/images/bg-auth-calm.jpg')",
      }}
    >
      <div className="w-full max-w-md">
        <Card variant="strong" padding="lg" className="animate-slide-up">
          <div className="text-center mb-8">
            <div className="inline-flex items-center justify-center w-16 h-16 rounded-2xl mx-auto mb-4 bg-slate-900/80 border border-cyan-500/30 shadow-[0_0_18px_rgba(1,169,254,0.3)]">
              <img src="/icons/logo-green-mark.png" alt="Euno logo" className="w-10 h-10 object-contain" />
            </div>
            <h1 className="text-2xl font-extrabold text-white">Reset your password</h1>
            <p className="text-slate-400 mt-2">
              We'll email you a secure link to choose a new password
            </p>
          </div>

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
            <form onSubmit={handleSubmit} className="space-y-5">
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
        </Card>
      </div>
    </div>
  )
}
