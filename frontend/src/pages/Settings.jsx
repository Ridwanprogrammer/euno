import { useState } from 'react'
import { useAuth } from '../stores/authStore'
import { Bell, LogOut, HelpCircle, ExternalLink } from 'lucide-react'
import { useNavigate, Link } from 'react-router-dom'

export function SettingsPage() {
  const { user, logout } = useAuth()
  const navigate = useNavigate()
  const [notifications, setNotifications] = useState(() => localStorage.getItem('sf-notify') !== 'off')

  function changeNotifications(next) {
    setNotifications(next)
    localStorage.setItem('sf-notify', next ? 'on' : 'off')
  }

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
        <h2>Notifications</h2>
        <p>Show upcoming academic deadlines in the header.</p>
        <label className="sf-toggle-row">
          <Bell size={17} />
          <span>Deadline reminders</span>
          <input type="checkbox" checked={notifications} onChange={(e) => changeNotifications(e.target.checked)} />
          <span className="sf-switch" aria-hidden="true" />
        </label>
      </div>

      <div className="sf-settings-group">
        <h2>Account</h2>
        <p>Signed in as {user?.full_name || user?.username || 'Student'}{user?.email ? ` (${user.email})` : ''}</p>
        <button type="button" className="sf-btn-outline is-danger" onClick={signOut}><LogOut size={16} /> Sign out</button>
      </div>

      <div className="sf-settings-group">
        <h2>Help &amp; Support</h2>
        <p>Guides and answers for using Euno.</p>
        <Link to="/help" className="sf-btn-outline"><HelpCircle size={16} /> Help &amp; Support <ExternalLink size={14} /></Link>
      </div>
    </div>
  )
}

export default SettingsPage
