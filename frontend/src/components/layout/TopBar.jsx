import { useState, useRef, useEffect, useMemo } from 'react'
import { NavLink, useNavigate } from 'react-router-dom'
import { useAuth } from '../../stores/authStore'
import { Menu, Search, Bell, ChevronRight, LogOut, User } from 'lucide-react'

/* Semester events — single source shared with the Calendar page. */
export function getSemesterEvents() {
  return [
    { date: new Date(2026, 7, 16), title: 'Resumption Date', type: 'milestone' },
    { date: new Date(2026, 7, 17), title: 'Registration Begins', type: 'milestone' },
    { date: new Date(2026, 7, 29), title: 'Registration Ends', type: 'milestone' },
    { date: new Date(2026, 7, 31), title: 'Lectures Begin', type: 'milestone' },
    { date: new Date(2026, 11, 7), title: 'CA Results Submission Starts', type: 'test' },
    { date: new Date(2026, 11, 11), title: 'CA Results Submission Ends', type: 'test' },
    { date: new Date(2026, 11, 12), title: 'Lectures End', type: 'milestone' },
    { date: new Date(2026, 11, 14), title: 'Examinations Begin', type: 'exam' },
    { date: new Date(2027, 0, 9), title: 'Examinations End', type: 'exam' },
    { date: new Date(2027, 0, 11), title: 'First Semester Break Begins', type: 'holiday' },
    { date: new Date(2027, 0, 24), title: 'First Semester Break Ends', type: 'holiday' },
  ]
}

// The page owns its heading; the topbar only shows where you are.
function getPageMeta(pathname) {
  if (pathname === '/dashboard') return { context: 'Your workspace' }
  if (pathname === '/courses') return { context: 'Courses' }
  if (pathname.startsWith('/courses/')) return { context: 'Course workspace' }
  if (pathname === '/notes') return { context: 'Your library' }
  if (pathname === '/glossary') return { context: 'Study reference' }
  if (pathname === '/calendar') return { context: 'Academic dates' }
  if (pathname === '/progress') return { context: 'Your record' }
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

const eventColor = {
  exam: 'var(--sf-citron)',
  test: '#f7b955',
  milestone: 'var(--sf-cyan)',
  holiday: 'var(--sf-text-3)',
}

export function TopBar({ onMenuClick, onSearchClick, pathname }) {
  const navigate = useNavigate()
  const { user, logout } = useAuth()
  const [showNotifications, setShowNotifications] = useState(false)
  const [showProfile, setShowProfile] = useState(false)
  const notificationsRef = useRef(null)
  const profileRef = useRef(null)

  const firstName = (user?.full_name || user?.username || 'Student').split(' ')[0]
  const displayName = user?.isAdmin ? 'White Dragon' : firstName
  const meta = getPageMeta(pathname)

  const upcoming = useMemo(() => {
    const now = new Date()
    return getSemesterEvents()
      .filter((e) => e.date > now)
      .sort((a, b) => a.date - b.date)
      .slice(0, 4)
  }, [])

  useEffect(() => {
    function closeOnOutside(e) {
      if (notificationsRef.current && !notificationsRef.current.contains(e.target)) {
        setShowNotifications(false)
      }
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

        <div className="sf-popover-anchor" ref={notificationsRef}>
          <button
            type="button"
            className="sf-icon-btn"
            onClick={() => setShowNotifications((v) => !v)}
            aria-label={`Notifications (${upcoming.length})`}
            aria-expanded={showNotifications}
          >
            <Bell size={18} />
            {upcoming.length > 0 && <span className="sf-notif-dot">{upcoming.length}</span>}
          </button>
          {showNotifications && (
            <div className="sf-popover sf-notif-popover" role="dialog" aria-label="Upcoming deadlines">
              <div className="sf-popover-head">
                <strong>Upcoming deadlines</strong>
                <NavLink to="/calendar" onClick={() => setShowNotifications(false)}>View calendar <ChevronRight size={14} /></NavLink>
              </div>
              {upcoming.map((event) => {
                const days = Math.ceil((event.date - new Date()) / 86400000)
                return (
                  <div className="sf-notif-item" key={event.title}>
                    <span className="sf-notif-mark" style={{ background: eventColor[event.type] }} />
                    <span className="sf-notif-copy">
                      <strong>{event.title}</strong>
                      <span>{event.date.toLocaleDateString('en-US', { month: 'short', day: 'numeric' })} · in {days} {days === 1 ? 'day' : 'days'}</span>
                    </span>
                  </div>
                )
              })}
            </div>
          )}
        </div>

        <div className="sf-popover-anchor" ref={profileRef}>
          <button
            type="button"
            className="sf-avatar-btn"
            onClick={() => setShowProfile((v) => !v)}
            aria-label="Account menu"
            aria-expanded={showProfile}
          >
            {firstName.charAt(0).toUpperCase()}
          </button>
          {showProfile && (
            <div className="sf-popover sf-profile-popover" role="dialog" aria-label="Account">
              <div className="sf-profile-head">
                <strong>{user?.full_name || user?.username || 'Student'}</strong>
                <span>{user?.email || ''}</span>
              </div>
              <button type="button" className="sf-popover-action" onClick={() => { setShowProfile(false); navigate('/settings') }}>
                <User size={16} /> Settings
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
