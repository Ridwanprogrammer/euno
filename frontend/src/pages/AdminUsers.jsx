import { useMemo, useState } from 'react'
import { useQuery } from '@tanstack/react-query'
import { CalendarDays, GraduationCap, Search, Users } from 'lucide-react'
import { getAdminDirectory } from '../lib/adminDirectory'
import { PageLoading } from '../components/ui/LoadingState'

function formatDate(value) {
  if (!value) return 'Not available'
  return new Intl.DateTimeFormat(undefined, { dateStyle: 'medium' }).format(new Date(value))
}

export function AdminUsers() {
  const [search, setSearch] = useState('')
  const { data: users = [], isLoading, isError, error, refetch } = useQuery({
    queryKey: ['admin-user-directory'],
    queryFn: getAdminDirectory,
  })

  const filteredUsers = useMemo(() => {
    const term = search.trim().toLowerCase()
    if (!term) return users
    return users.filter((user) => [
      user.fullName,
      user.username,
      user.email,
      user.university,
      user.program,
      user.level,
      user.semester,
    ].some((value) => String(value || '').toLowerCase().includes(term)))
  }, [users, search])

  if (isLoading) return <PageLoading label="Loading student directory…" />

  return (
    <div className="sf-admin-users">
      <header className="sf-page-heading">
        <p className="sf-page-kicker">ADMINISTRATION</p>
        <h1>Student directory</h1>
        <p>Study profiles appear here after students complete onboarding. Authentication-only accounts are not included.</p>
      </header>

      <section className="sf-admin-users__toolbar" aria-label="Directory controls">
        <div className="sf-admin-users__summary">
          <Users size={20} aria-hidden="true" />
          <span><strong>{users.length}</strong> student profiles</span>
        </div>
        <label className="sf-admin-users__search">
          <Search size={17} aria-hidden="true" />
          <input
            type="search"
            value={search}
            onChange={(event) => setSearch(event.target.value)}
            placeholder="Search students or study details"
            aria-label="Search student directory"
          />
        </label>
      </section>

      {isError ? (
        <section className="sf-admin-users__message" role="alert">
          <p>Could not load student profiles. {error?.message || 'Check your connection and permissions.'}</p>
          <button type="button" onClick={() => refetch()}>Try again</button>
        </section>
      ) : filteredUsers.length === 0 ? (
        <section className="sf-empty-state">
          <Users size={34} aria-hidden="true" />
          <h2>{users.length ? 'No matching students' : 'No student profiles yet'}</h2>
          <p>{users.length
            ? 'Try another name, email, university, or program.'
            : 'Student profiles will appear here after students complete onboarding.'}</p>
        </section>
      ) : (
        <section className="sf-admin-users__list" aria-label="Student profiles">
          {filteredUsers.map((user) => (
            <article className="sf-admin-users__card" key={user.$id}>
              <div className="sf-admin-users__identity">
                <span className="sf-admin-users__avatar" aria-hidden="true">
                  {(user.fullName || user.username || '?').charAt(0).toUpperCase()}
                </span>
                <div>
                  <h2>{user.fullName || user.username || 'Unnamed student'}</h2>
                  <a href={`mailto:${user.email}`}>{user.email || 'No email available'}</a>
                  {user.username && <p>@{user.username}</p>}
                </div>
                <span className={`sf-admin-users__status${user.onboardingComplete ? ' is-complete' : ''}`}>
                  {user.onboardingComplete ? 'Onboarded' : 'Setup incomplete'}
                </span>
              </div>

              <div className="sf-admin-users__details">
                <p><GraduationCap size={16} aria-hidden="true" /><span>{[user.university, user.program].filter(Boolean).join(' · ') || 'Study details not provided'}</span></p>
                <p><CalendarDays size={16} aria-hidden="true" /><span>{[user.level, user.semester].filter(Boolean).join(' · ') || 'Level and semester not provided'}</span></p>
              </div>

              <div className="sf-admin-users__courses">
                <strong>Selected courses</strong>
                <span>{user.selectedCourses.length ? user.selectedCourses.join(', ') : 'None selected'}</span>
              </div>

              <p className="sf-admin-users__created">Profile created {formatDate(user.$createdAt)}</p>
            </article>
          ))}
        </section>
      )}
    </div>
  )
}
