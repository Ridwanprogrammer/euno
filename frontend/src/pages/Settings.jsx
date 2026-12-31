import { useAuth } from '../stores/authStore'
import { LogOut, HelpCircle, ChevronRight, UserRound } from 'lucide-react'
import { useNavigate, Link } from 'react-router-dom'

export function SettingsPage() {
  const { user, logout } = useAuth()
  const navigate = useNavigate()

  async function signOut() {
    await logout()
    navigate('/login')
  }

  return (
    <div className="sf-settings-page">
      <div className="sf-page-heading">
        <h1>Settings</h1>
        <p>Make the workspace feel like yours.</p>
      </div>

      <div className="sf-settings-group">
        <h2>Profile</h2>
        <p>Update your profile picture, discipline, level, semester, and optional university.</p>
        <Link to="/profile" className="sf-btn-outline"><UserRound size={16} /> Edit profile</Link>
      </div>

      <div className="sf-settings-group">
        <h2>Account</h2>
        <p>Signed in as {user?.full_name || user?.username || 'Student'}{user?.email ? ` (${user.email})` : ''}</p>
        <button type="button" className="sf-btn-outline is-danger" onClick={signOut}><LogOut size={16} /> Sign out</button>
      </div>

      <div className="sf-settings-group">
        <h2>Help &amp; Support</h2>
        <p>Guides and answers for using Euno.</p>
        <Link to="/help" className="sf-btn-outline"><HelpCircle size={16} /> Help &amp; Support <ChevronRight size={14} /></Link>
      </div>
    </div>
  )
}

export default SettingsPage
