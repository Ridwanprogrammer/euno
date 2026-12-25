import { useState } from 'react'
import { useNavigate, useSearchParams } from 'react-router-dom'
import { Card } from '../components/ui/Card'
import { Button } from '../components/ui/Button'
import { Input } from '../components/ui/Input'
import { CheckCircle, Lock, AlertCircle } from 'lucide-react'
import { useAuth } from '../stores/authStore'

export function ResetPassword() {
  const [params] = useSearchParams()
  const navigate = useNavigate()
  const { resetPassword } = useAuth()
  const userId = params.get('userId')
  const secret = params.get('secret')

  const [formData, setFormData] = useState({ password: '', confirmPassword: '' })
  const [error, setError] = useState('')
  const [isLoading, setIsLoading] = useState(false)

  const valid = Boolean(userId && secret)

  const handleSubmit = async (e) => {
    e.preventDefault()
    setError('')
    if (formData.password !== formData.confirmPassword) {
      setError('Passwords do not match.')
      return
    }
    if (formData.password.length < 8) {
      setError('Password must be at least 8 characters.')
      return
    }
    setIsLoading(true)
    try {
      await resetPassword(userId, secret, formData.password)
      navigate('/login?reset=true', { replace: true })
    } catch (err) {
      setError(err.message || 'This reset link is invalid or has expired. Request a new one.')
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
            <h1 className="text-2xl font-extrabold text-white">Choose a new password</h1>
            <p className="text-slate-400 mt-2">Use at least 8 characters</p>
          </div>

          {!valid ? (
            <div className="p-4 bg-rose-500/10 border border-rose-500/20 rounded-lg text-rose-300 text-sm flex gap-3">
              <AlertCircle size={20} className="shrink-0" aria-hidden="true" />
              This link is missing its reset token. Open the link from your email, or request a new one.
            </div>
          ) : (
            <form onSubmit={handleSubmit} className="space-y-5">
              {error && (
                <div className="p-3 bg-rose-500/10 border border-rose-500/20 rounded-lg text-rose-400 text-sm">
                  {error}
                </div>
              )}
              <Input
                label="New password"
                name="password"
                type="password"
                value={formData.password}
                onChange={(e) => setFormData((p) => ({ ...p, password: e.target.value }))}
                placeholder="At least 8 characters"
                leftIcon={<Lock size={18} />}
                required
                autoComplete="new-password"
                fullWidth
                showPasswordToggle
              />
              <Input
                label="Confirm new password"
                name="confirmPassword"
                type="password"
                value={formData.confirmPassword}
                onChange={(e) => setFormData((p) => ({ ...p, confirmPassword: e.target.value }))}
                placeholder="Repeat your new password"
                leftIcon={<Lock size={18} />}
                required
                autoComplete="new-password"
                fullWidth
                showPasswordToggle
              />
              <Button type="submit" variant="primary" fullWidth loading={isLoading}>
                <CheckCircle size={16} className="mr-2" /> Update password
              </Button>
            </form>
          )}
        </Card>
      </div>
    </div>
  )
}
