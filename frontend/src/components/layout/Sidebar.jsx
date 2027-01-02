import { NavLink } from 'react-router-dom'
import {
  Home, BookOpen, FileText, FileQuestion, Sparkles, Bot, BarChart3,
  Settings, X, Users, ClipboardList, UserRound,
} from 'lucide-react'
import { StudentAvatar } from '../StudentAvatar'

const groups = [
  {
    label: 'Study',
    items: [
      { name: 'Dashboard', href: '/dashboard', end: true, icon: Home },
      { name: 'My Courses', href: '/courses', icon: BookOpen },
      { name: 'Notes', href: '/notes', icon: FileText },
      { name: 'Past Questions', href: '/past-questions', icon: FileQuestion },
      { name: 'Glossary', href: '/glossary', icon: Sparkles },
    ],
  },
  {
    label: 'Tools',
    items: [
      { name: 'AI Tutor', href: '/chat', icon: Bot },
      { name: 'Progress', href: '/progress', icon: BarChart3 },
      { name: 'Profile', href: '/profile', icon: UserRound },
    ],
  },
]

export function Sidebar({ isOpen, onClose, user }) {
  const firstName = (user?.full_name || user?.username || 'Student').split(' ')[0]

  return (
    <>
      {isOpen && (
        <div
          className="sf-sidebar-backdrop"
          aria-hidden="true"
          onClick={onClose}
        />
      )}
      <aside className={`sf-sidebar ${isOpen ? 'is-open' : ''}`} aria-label="Main navigation">
        <div className="sf-sidebar-brand-row">
          <NavLink to="/dashboard" onClick={onClose} className="sf-sidebar-brand" aria-label="Euno home">
            <img src="/icons/euno-mark.svg" alt="" className="sf-sidebar-logo" />
            <span className="sf-sidebar-wordmark">Euno</span>
          </NavLink>
          <button type="button" className="sf-sidebar-close" onClick={onClose} aria-label="Close navigation">
            <X size={18} />
          </button>
        </div>

        <nav className="sf-sidebar-nav" aria-label="Primary">
          {groups.map((group) => (
            <div className="sf-nav-group" key={group.label}>
              <p className="sf-nav-group-label">{group.label}</p>
              {group.items.map((item) => {
                const Icon = item.icon
                return (
                  <NavLink
                    key={item.href}
                    to={item.href}
                    end={item.end}
                    onClick={onClose}
                    className={({ isActive }) => `sf-nav-link${isActive ? ' is-active' : ''}`}
                  >
                    <Icon size={19} strokeWidth={1.7} className="sf-nav-icon" aria-hidden="true" />
                    <span>{item.name}</span>
                  </NavLink>
                )
              })}
            </div>
          ))}
          {user?.isAdmin && (
            <div className="sf-nav-group" key="Admin">
              <p className="sf-nav-group-label">Admin</p>
              <NavLink
                to="/admin/users"
                onClick={onClose}
                className={({ isActive }) => `sf-nav-link${isActive ? ' is-active' : ''}`}
              >
                <Users size={19} strokeWidth={1.7} className="sf-nav-icon" aria-hidden="true" />
                <span>Users</span>
              </NavLink>
              <NavLink
                to="/admin/course-requests"
                onClick={onClose}
                className={({ isActive }) => `sf-nav-link${isActive ? ' is-active' : ''}`}
              >
                <ClipboardList size={19} strokeWidth={1.7} className="sf-nav-icon" aria-hidden="true" />
                <span>Course requests</span>
              </NavLink>
            </div>
          )}
        </nav>

        <div className="sf-sidebar-footer">
          <div className="sf-sidebar-user">
            <NavLink to="/profile" onClick={onClose} className="sf-sidebar-group" aria-label="Open profile">
              <span className="sf-sidebar-avatar">
                <StudentAvatar
                  user={user}
                  name={user?.full_name || user?.username || 'Student'}
                  size={34}
                  style={{ borderRadius: '10px' }}
                />
              </span>
              <span className="sf-sidebar-user-meta">
                <strong>{user?.isAdmin ? 'White Dragon' : firstName}</strong>
                <span>{user?.isAdmin ? 'Admin account' : 'Student workspace'}</span>
              </span>
            </NavLink>
            <NavLink to="/settings" onClick={onClose} className="sf-sidebar-settings" aria-label="Settings" title="Settings">
              <Settings size={17} strokeWidth={1.7} />
            </NavLink>
          </div>
        </div>
      </aside>
    </>
  )
}

export default Sidebar
