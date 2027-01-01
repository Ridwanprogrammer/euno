import { useCallback, useEffect, useMemo, useRef, useState } from 'react'
import { createPortal } from 'react-dom'
import { useQuery, useQueryClient } from '@tanstack/react-query'
import {
  AlertTriangle,
  Check,
  ChevronRight,
  Copy,
  Search,
  Trash2,
  Users,
  X,
} from 'lucide-react'
import { deleteAdminUser, getAdminDirectory } from '../lib/adminDirectory'
import { useAuth } from '../stores/authStore'
import { PageLoading } from '../components/ui/LoadingState'

function formatDateTime(value) {
  if (!value) return 'Not available'
  const date = new Date(value)
  if (Number.isNaN(date.getTime())) return 'Not available'
  return new Intl.DateTimeFormat(undefined, {
    dateStyle: 'medium',
    timeStyle: 'short',
  }).format(date)
}

function statusLabel(user) {
  return user.onboardingComplete ? 'Onboarded' : 'Not onboarded'
}

function DetailRow({ label, children }) {
  return (
    <div className="sf-admin-detail-row">
      <dt>{label}</dt>
      <dd>{children}</dd>
    </div>
  )
}

function UserDetailModal({ user, isSelf, onClose, onDeleted }) {
  const [copied, setCopied] = useState(false)
  const [confirmingDelete, setConfirmingDelete] = useState(false)
  const [deleting, setDeleting] = useState(false)
  const [actionError, setActionError] = useState('')
  const closeButtonRef = useRef(null)
  const closeRef = useRef(onClose)
  const copyTimerRef = useRef(null)

  useEffect(() => {
    closeRef.current = onClose
  }, [onClose])

  useEffect(() => {
    const previousFocus = document.activeElement
    const previousOverflow = document.body.style.overflow
    document.body.style.overflow = 'hidden'
    closeButtonRef.current?.focus()

    const handleKeyDown = (event) => {
      if (event.key === 'Escape') {
        event.preventDefault()
        closeRef.current?.()
      }
    }
    document.addEventListener('keydown', handleKeyDown)

    return () => {
      document.removeEventListener('keydown', handleKeyDown)
      document.body.style.overflow = previousOverflow
      if (previousFocus instanceof HTMLElement) previousFocus.focus()
    }
  }, [])

  useEffect(() => () => {
    if (copyTimerRef.current) clearTimeout(copyTimerRef.current)
  }, [])

  const copyEmail = async () => {
    const email = user.email || ''
    if (!email) {
      setActionError('This user has no email address to copy.')
      return
    }
    setActionError('')
    try {
      if (navigator.clipboard?.writeText) {
        await navigator.clipboard.writeText(email)
      } else {
        const input = document.createElement('textarea')
        input.value = email
        input.setAttribute('readonly', '')
        input.style.position = 'fixed'
        input.style.opacity = '0'
        document.body.appendChild(input)
        input.select()
        document.execCommand('copy')
        input.remove()
      }
      setCopied(true)
      if (copyTimerRef.current) clearTimeout(copyTimerRef.current)
      copyTimerRef.current = setTimeout(() => setCopied(false), 2000)
    } catch {
      setActionError('Could not copy the email. Select it below and copy manually.')
    }
  }

  const handleDelete = async () => {
    setDeleting(true)
    setActionError('')
    try {
      await deleteAdminUser(user.$id)
      onDeleted(user)
    } catch (error) {
      setActionError(error?.message || 'Could not delete this user.')
      setDeleting(false)
    }
  }

  const displayName = user.fullName || user.accountName || 'Unnamed user'

  return createPortal(
    <div
      className="sf-admin-modal-backdrop"
      onMouseDown={(event) => {
        if (event.target === event.currentTarget && !deleting) closeRef.current?.()
      }}
    >
      <section
        className="sf-admin-modal"
        role="dialog"
        aria-modal="true"
        aria-labelledby="sf-admin-user-detail-title"
      >
        <header className="sf-admin-modal__head">
          <div className="sf-admin-modal__identity">
            <p className="sf-page-kicker">USER DETAILS</p>
            <h2 id="sf-admin-user-detail-title">{displayName}</h2>
            <p className="sf-admin-modal__email">{user.email || 'No email address'}</p>
          </div>
          <button
            ref={closeButtonRef}
            type="button"
            className="sf-admin-modal__icon-btn"
            onClick={() => closeRef.current?.()}
            aria-label="Close user details"
            disabled={deleting}
          >
            <X size={18} />
          </button>
        </header>

        <div className="sf-admin-modal__actions">
          <span className={`sf-admin-users__status${user.onboardingComplete ? ' is-complete' : ''}`}>
            {statusLabel(user)}
          </span>
          <div className="sf-admin-modal__action-buttons">
            <button
              type="button"
              className="sf-admin-modal__btn"
              onClick={copyEmail}
              disabled={!user.email}
            >
              {copied ? <Check size={15} /> : <Copy size={15} />}
              {copied ? 'Copied' : 'Copy email'}
            </button>
            {!isSelf && (
              <button
                type="button"
                className="sf-admin-modal__btn is-danger"
                onClick={() => setConfirmingDelete(true)}
                disabled={deleting || confirmingDelete}
              >
                <Trash2 size={15} />
                Delete user
              </button>
            )}
          </div>
        </div>

        {isSelf && (
          <p className="sf-admin-modal__hint">This is your admin account and cannot be deleted here.</p>
        )}

        {actionError && (
          <p className="sf-admin-modal__error" role="alert">{actionError}</p>
        )}

        {confirmingDelete && !isSelf && (
          <div className="sf-admin-confirm" role="alertdialog" aria-label="Confirm user deletion">
            <AlertTriangle size={18} aria-hidden="true" />
            <div>
              <strong>Delete this user permanently?</strong>
              <p>
                This removes their login account, profile, selected courses, course requests,
                progress, and chat history. This cannot be undone.
              </p>
              <div className="sf-admin-confirm__actions">
                <button
                  type="button"
                  className="sf-admin-modal__btn"
                  onClick={() => setConfirmingDelete(false)}
                  disabled={deleting}
                >
                  Cancel
                </button>
                <button
                  type="button"
                  className="sf-admin-modal__btn is-danger"
                  onClick={handleDelete}
                  disabled={deleting}
                >
                  {deleting ? 'Deleting...' : 'Delete permanently'}
                </button>
              </div>
            </div>
          </div>
        )}

        <div className="sf-admin-modal__body">
          <section className="sf-admin-detail-section">
            <h3>Account</h3>
            <dl className="sf-admin-detail-list">
              <DetailRow label="Email">{user.email || 'Not provided'}</DetailRow>
              <DetailRow label="Name">{displayName}</DetailRow>
              <DetailRow label="Account name">{user.accountName || 'Not provided'}</DetailRow>
              <DetailRow label="Username">{user.username ? `@${user.username}` : 'Not provided'}</DetailRow>
              <DetailRow label="User ID"><span className="sf-admin-detail-mono">{user.$id}</span></DetailRow>
              <DetailRow label="Email verified">{user.emailVerification ? 'Yes' : 'No'}</DetailRow>
              <DetailRow label="Account created">
                {user.accountMissing ? 'Account record not found' : formatDateTime(user.accountCreatedAt)}
              </DetailRow>
              <DetailRow label="Last active">
                {user.accessedAt ? formatDateTime(user.accessedAt) : 'No activity recorded'}
              </DetailRow>
            </dl>
          </section>

          <section className="sf-admin-detail-section">
            <h3>Study profile</h3>
            {user.hasProfile ? (
              <>
                <dl className="sf-admin-detail-list">
                  <DetailRow label="Discipline">{user.discipline || user.program || 'Not provided'}</DetailRow>
                  <DetailRow label="Program">{user.program || 'Not provided'}</DetailRow>
                  <DetailRow label="Level">{user.level || 'Not provided'}</DetailRow>
                  <DetailRow label="Semester">{user.semester || 'Not provided'}</DetailRow>
                  <DetailRow label="University">{user.university || 'Not provided'}</DetailRow>
                  <DetailRow label="Profile created">{formatDateTime(user.profileCreatedAt)}</DetailRow>
                </dl>
                <div className="sf-admin-detail-courses">
                  <strong>Selected courses</strong>
                  {user.selectedCourses.length ? (
                    <ul>
                      {user.selectedCourses.map((course) => (
                        <li key={course}>{course}</li>
                      ))}
                    </ul>
                  ) : (
                    <p>None selected</p>
                  )}
                </div>
              </>
            ) : (
              <p className="sf-admin-detail-empty">
                This user has not completed onboarding yet. No study profile has been saved.
              </p>
            )}
          </section>
        </div>
      </section>
    </div>,
    document.body
  )
}

export function AdminUsers() {
  const { user: currentUser } = useAuth()
  const queryClient = useQueryClient()
  const [search, setSearch] = useState('')
  const [selectedUserId, setSelectedUserId] = useState('')
  const [notice, setNotice] = useState('')

  const { data, isLoading, isError, error, refetch } = useQuery({
    queryKey: ['admin-user-directory'],
    queryFn: getAdminDirectory,
  })

  const users = useMemo(() => data?.users || [], [data?.users])
  const accountsError = data?.accountsError || ''

  const counts = useMemo(() => {
    const onboarded = users.filter((user) => user.onboardingComplete).length
    return {
      onboarded,
      notOnboarded: users.length - onboarded,
    }
  }, [users])

  const filteredUsers = useMemo(() => {
    const term = search.trim().toLowerCase()
    if (!term) return users
    return users.filter((user) => [
      user.fullName,
      user.accountName,
      user.email,
      statusLabel(user),
    ].some((value) => String(value || '').toLowerCase().includes(term)))
  }, [users, search])

  const selectedUser = selectedUserId
    ? users.find((user) => user.$id === selectedUserId) || null
    : null

  const closeDetails = useCallback(() => {
    setSelectedUserId('')
  }, [])

  const handleDeleted = useCallback((deletedUser) => {
    setSelectedUserId('')
    setNotice(`Deleted ${deletedUser.email || deletedUser.fullName || 'user'}.`)
    queryClient.invalidateQueries({ queryKey: ['admin-user-directory'] })
  }, [queryClient])

  const isSelf = Boolean(selectedUser && currentUser && (
    selectedUser.$id === currentUser.$id ||
    (selectedUser.email && currentUser.email &&
      selectedUser.email.toLowerCase() === currentUser.email.toLowerCase())
  ))

  if (isLoading) return <PageLoading label="Loading users..." />

  return (
    <div className="sf-admin-users">
      <header className="sf-page-heading">
        <p className="sf-page-kicker">ADMINISTRATION</p>
        <h1>Users</h1>
        <p>Every registered account, including people who have not finished onboarding. Select a user to see their full details.</p>
      </header>

      <section className="sf-admin-users__toolbar" aria-label="User directory controls">
        <div className="sf-admin-users__summary">
          <Users size={20} aria-hidden="true" />
          <span>
            <strong>{users.length}</strong> {users.length === 1 ? 'user' : 'users'}
            {' '}({counts.onboarded} onboarded, {counts.notOnboarded} not onboarded)
          </span>
        </div>
        <label className="sf-admin-users__search">
          <Search size={17} aria-hidden="true" />
          <input
            type="search"
            value={search}
            onChange={(event) => setSearch(event.target.value)}
            placeholder="Search by name or email"
            aria-label="Search users by name or email"
          />
        </label>
      </section>

      {notice && (
        <p className="sf-admin-notice" role="status">
          <span>{notice}</span>
          <button type="button" onClick={() => setNotice('')} aria-label="Dismiss message">
            <X size={15} />
          </button>
        </p>
      )}

      {accountsError && (
        <p className="sf-admin-warning" role="status">
          Could not load every registered account ({accountsError}). Showing profile records only.
        </p>
      )}

      {isError ? (
        <section className="sf-admin-users__message" role="alert">
          <p>Could not load users. {error?.message || 'Check your connection and permissions.'}</p>
          <button type="button" onClick={() => refetch()}>Try again</button>
        </section>
      ) : filteredUsers.length === 0 ? (
        <section className="sf-empty-state">
          <Users size={34} aria-hidden="true" />
          <h2>{users.length ? 'No matching users' : 'No users yet'}</h2>
          <p>{users.length
            ? 'Try another name or email.'
            : 'Registered accounts will appear here, even before onboarding is complete.'}</p>
        </section>
      ) : (
        <section className="sf-admin-users__list sf-admin-users__list--compact" aria-label="Users">
          {filteredUsers.map((user) => (
            <button
              type="button"
              className="sf-admin-user-row"
              key={user.$id}
              onClick={() => {
                setNotice('')
                setSelectedUserId(user.$id)
              }}
            >
              <span className="sf-admin-user-row__person">
                <span className="sf-admin-user-row__name">
                  {user.fullName || user.accountName || 'Unnamed user'}
                </span>
                <span className="sf-admin-user-row__email">{user.email || 'No email address'}</span>
              </span>
              <span className={`sf-admin-users__status${user.onboardingComplete ? ' is-complete' : ''}`}>
                {statusLabel(user)}
              </span>
              <ChevronRight size={17} className="sf-admin-user-row__chevron" aria-hidden="true" />
            </button>
          ))}
        </section>
      )}

      {selectedUser && (
        <UserDetailModal
          key={selectedUser.$id}
          user={selectedUser}
          isSelf={isSelf}
          onClose={closeDetails}
          onDeleted={handleDeleted}
        />
      )}
    </div>
  )
}
