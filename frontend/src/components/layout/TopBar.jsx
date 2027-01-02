import { useState, useRef, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { useAuth } from '../../stores/authStore'
import { Menu, Search, LogOut, User, Settings } from 'lucide-react'
import { StudentAvatar } from '../StudentAvatar'

// The page owns its heading; the topbar only shows where you are.
function getPageMeta(pathname) {
  if (pathname === '/dashboard') return { context: 'Your workspace' }
  if (pathname === '/courses') return { context: 'Courses' }
  if (pathname.startsWith('/courses/')) return { context: 'Course workspace' }
  if (pathname === '/notes') return { context: 'Your library' }
  if (pathname === '/past-questions') return { context: 'Exam practice' }
  if (pathname === '/glossary') return { context: 'Study reference' }
  if (pathname === '/progress') return { context: 'Your record' }
  if (pathname === '/profile') return { context: 'Profile' }
  if (pathname === '/settings') return { context: 'Preferences' }
  if (pathname === '/help') return { context: 'Support' }
  return { context: 'Euno' }
}

function greeting() {
  const hour = new Date().getHours()
  if (hour < 12) return 'Good morning'
  if (hour < 17) return 'Good afternoon'
  return 'Good evening'
}

export function TopBar({ onMenuClick, onSearchClick, pathname }) {
  const navigate = useNavigate()
  const { user, logout } = useAuth()
  const [showProfile, setShowProfile] = useState(false)
  const profileRef = useRef(null)

  const firstName = (user?.full_name || user?.username || 'Student').split(' ')[0]
  const displayName = user?.isAdmin ? 'White Dragon' : firstName
  const meta = getPageMeta(pathname)

  useEffect(() => {
    function closeOnOutside(e) {
      if (profileRef.current && !profileRef.current.contains(e.target)) {
        setShowProfile(false)
      }
    }
    document.addEventListener('pointerdown', closeOnOutside)
    return () => document.removeEventListener('pointerdown', closeOnOutside)
  }, [])

  async function handleLogout() {
    await logout()
    setShowProfile(false)
    navigate('/login')
  }

  return (
    <header className="sf-topbar">
      <div className="sf-topbar-left">
        <button type="button" className="sf-icon-btn sf-menu-btn" onClick={onMenuClick} aria-label="Toggle navigation">
          <Menu size={20} />
        </button>
        <div className="sf-topbar-titles">
          <p className="sf-topbar-greeting">{greeting()}, {displayName}</p>
          <p className="sf-topbar-context">{meta.context}</p>
        </div>
      </div>

      <div className="sf-topbar-actions">
        <button type="button" className="sf-search-trigger" onClick={onSearchClick} aria-label="Search">
          <Search size={17} aria-hidden="true" />
          <span>Search anything...</span>
          <kbd>Ctrl K</kbd>
        </button>

        <div className="sf-popover-anchor" ref={profileRef}>
          <button
            type="button"
            className="sf-avatar-btn"
            onClick={() => setShowProfile((v) => !v)}
            aria-label="Account menu"
            aria-expanded={showProfile}
          >
            <StudentAvatar
              user={user}
              name={user?.full_name || user?.username || 'Student'}
              size={36}
              style={{ borderRadius: '9999px' }}
            />
          </button>
          {showProfile && (
            <div className="sf-popover sf-profile-popover" role="dialog" aria-label="Account">
              <div className="sf-profile-head">
                <strong>{user?.full_name || user?.username || 'Student'}</strong>
                <span>{user?.email || ''}</span>
              </div>
              <button type="button" className="sf-popover-action" onClick={() => { setShowProfile(false); navigate('/profile') }}>
                <User size={16} /> Profile
              </button>
              <button type="button" className="sf-popover-action" onClick={() => { setShowProfile(false); navigate('/settings') }}>
                <Settings size={16} /> Settings
              </button>
              <button type="button" className="sf-popover-action is-danger" onClick={handleLogout}>
                <LogOut size={16} /> Sign out
              </button>
            </div>
          )}
        </div>
      </div>
    </header>
  )
}

export default TopBar
