import { NavLink } from 'react-router-dom'
import {
  Home, BookOpen, FileText, Sparkles, Bot, Calendar, BarChart3,
  Settings, X, Users,
} from 'lucide-react'

const groups = [
  {
    label: 'Study',
    items: [
      { name: 'Dashboard', href: '/dashboard', end: true, icon: Home },
      { name: 'My Courses', href: '/courses', icon: BookOpen },
      { name: 'Notes', href: '/notes', icon: FileText },
      { name: 'Glossary', href: '/glossary', icon: Sparkles },
    ],
  },
  {
    label: 'Tools',
    items: [
      { name: 'AI Tutor', href: '/chat', icon: Bot },
      { name: 'Calendar', href: '/calendar', icon: Calendar },
      { name: 'Progress', href: '/progress', icon: BarChart3 },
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
            <img src="/icons/logo-green-mark.png" alt="" className="sf-sidebar-logo" />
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
            </div>
          )}
        </nav>

        <div className="sf-sidebar-footer">
          <div className="sf-sidebar-user">
           <div className="sf-sidebar-group">
             <span className="sf-sidebar-avatar">{firstName.charAt(0).toUpperCase()}</span>
            <span className="sf-sidebar-user-meta">
              <strong>{user?.isAdmin ? 'White Dragon' : firstName}</strong>
              <span>{user?.isAdmin ? 'Admin account' : 'Student workspace'}</span>
            </span>
           </div>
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
