import { useMemo, useState } from 'react'
import { useQuery, useQueryClient } from '@tanstack/react-query'
import { Check, ClipboardList, Loader2, Search, X } from 'lucide-react'
import {
  listAllCourseRequests,
  updateCourseRequestStatus,
} from '../lib/courseRequests'
import { PageLoading } from '../components/ui/LoadingState'

const STATUS_FILTERS = ['all', 'pending', 'approved', 'rejected']

function formatDate(value) {
  if (!value) return 'Not available'
  return new Intl.DateTimeFormat(undefined, { dateStyle: 'medium', timeStyle: 'short' }).format(new Date(value))
}

export function AdminCourseRequests() {
  const queryClient = useQueryClient()
  const [search, setSearch] = useState('')
  const [statusFilter, setStatusFilter] = useState('all')
  const [savingId, setSavingId] = useState('')
  const [actionError, setActionError] = useState('')

  const { data: requests = [], isLoading, isError, error, refetch } = useQuery({
    queryKey: ['admin-course-requests'],
    queryFn: listAllCourseRequests,
  })

  const counts = useMemo(() => {
    const result = { all: requests.length, pending: 0, approved: 0, rejected: 0 }
    requests.forEach((request) => {
      const key = request.status || 'pending'
      if (result[key] !== undefined) result[key] += 1
    })
    return result
  }, [requests])

  const filtered = useMemo(() => {
    const term = search.trim().toLowerCase()
    return requests.filter((request) => {
      if (statusFilter !== 'all' && (request.status || 'pending') !== statusFilter) return false
      if (!term) return true
      return [
        request.code,
        request.title,
        request.level,
        request.semester,
        request.discipline,
        request.userEmail,
        request.userId,
        request.note,
      ].some((value) => String(value || '').toLowerCase().includes(term))
    })
  }, [requests, search, statusFilter])

  const handleStatus = async (requestId, status) => {
    setSavingId(requestId)
    setActionError('')
    try {
      await updateCourseRequestStatus(requestId, status)
      await queryClient.invalidateQueries({ queryKey: ['admin-course-requests'] })
    } catch (updateError) {
      setActionError(updateError?.message || 'Could not update this request.')
    } finally {
      setSavingId('')
    }
  }

  if (isLoading) return <PageLoading label="Loading course requests..." />

  return (
    <div className="sf-admin-users">
      <header className="sf-page-heading">
        <p className="sf-page-kicker">ADMINISTRATION</p>
        <h1>Course requests</h1>
        <p>Missing courses requested by students during onboarding or from My Courses.</p>
      </header>

      <section className="sf-admin-users__toolbar" aria-label="Course request controls">
        <div className="sf-admin-users__summary">
          <ClipboardList size={20} aria-hidden="true" />
          <span><strong>{counts.pending}</strong> pending of {counts.all} requests</span>
        </div>
        <label className="sf-admin-users__search">
          <Search size={17} aria-hidden="true" />
          <input
            type="search"
            value={search}
            onChange={(event) => setSearch(event.target.value)}
            placeholder="Search requests by code, title, or student"
            aria-label="Search course requests"
          />
        </label>
      </section>

      <div className="mb-4 flex flex-wrap gap-2">
        {STATUS_FILTERS.map((status) => (
          <button
            key={status}
            type="button"
            onClick={() => setStatusFilter(status)}
            aria-pressed={statusFilter === status}
            className={`rounded-full border px-3 py-1.5 text-xs font-semibold capitalize transition-colors ${
              statusFilter === status
                ? 'border-cyan-400/40 bg-cyan-500/15 text-cyan-200'
                : 'border-white/10 bg-white/5 text-slate-300 hover:bg-white/10'
            }`}
          >
            {status} ({counts[status] ?? 0})
          </button>
        ))}
      </div>

      {actionError && (
        <p className="mb-4 text-sm text-rose-300" role="alert">{actionError}</p>
      )}

      {isError ? (
        <section className="sf-admin-users__message" role="alert">
          <p>Could not load course requests. {error?.message || 'Check your connection and permissions.'}</p>
          <button type="button" onClick={() => refetch()}>Try again</button>
        </section>
      ) : filtered.length === 0 ? (
        <section className="sf-empty-state">
          <ClipboardList size={34} aria-hidden="true" />
          <h2>{requests.length ? 'No matching requests' : 'No course requests yet'}</h2>
          <p>{requests.length
            ? 'Try another status, code, title, or student.'
            : 'Requests submitted by students will appear here for review.'}</p>
        </section>
      ) : (
        <section className="sf-admin-users__list" aria-label="Course requests">
          {filtered.map((request) => {
            const status = request.status || 'pending'
            const isSaving = savingId === request.id
            return (
              <article className="sf-admin-users__card" key={request.id}>
                <div className="sf-admin-users__identity">
                  <div>
                    <h2>{request.code} — {request.title}</h2>
                    <p>{[request.level, request.semester, request.discipline].filter(Boolean).join(' · ') || 'Study details not provided'}</p>
                  </div>
                  <span className={`sf-admin-users__status${status === 'approved' ? ' is-complete' : ''}`}>
                    {status}
                  </span>
                </div>

                <div className="sf-admin-users__details">
                  <p>
                    <span>Requested by {request.userEmail || request.userId}</span>
                  </p>
                  {request.note && <p><span>Note: {request.note}</span></p>}
                </div>

                <div className="mt-3 flex flex-wrap items-center gap-2 border-t border-white/10 pt-3">
                  <button
                    type="button"
                    disabled={isSaving || status === 'approved'}
                    onClick={() => handleStatus(request.id, 'approved')}
                    className="inline-flex items-center gap-1.5 rounded-lg border border-emerald-400/30 bg-emerald-500/10 px-3 py-1.5 text-xs font-semibold text-emerald-200 hover:bg-emerald-500/20 disabled:cursor-not-allowed disabled:opacity-50"
                  >
                    {isSaving ? <Loader2 size={13} className="animate-spin" aria-hidden="true" /> : <Check size={13} aria-hidden="true" />}
                    Approve
                  </button>
                  <button
                    type="button"
                    disabled={isSaving || status === 'rejected'}
                    onClick={() => handleStatus(request.id, 'rejected')}
                    className="inline-flex items-center gap-1.5 rounded-lg border border-rose-400/30 bg-rose-500/10 px-3 py-1.5 text-xs font-semibold text-rose-200 hover:bg-rose-500/20 disabled:cursor-not-allowed disabled:opacity-50"
                  >
                    <X size={13} aria-hidden="true" />
                    Reject
                  </button>
                  {status !== 'pending' && (
                    <button
                      type="button"
                      disabled={isSaving}
                      onClick={() => handleStatus(request.id, 'pending')}
                      className="rounded-lg border border-white/10 bg-white/5 px-3 py-1.5 text-xs font-semibold text-slate-300 hover:bg-white/10 disabled:opacity-50"
                    >
                      Move back to pending
                    </button>
                  )}
                  <span className="ml-auto text-[11px] text-slate-400">
                    Requested {formatDate(request.createdAt)}
                  </span>
                </div>
              </article>
            )
          })}
        </section>
      )}
    </div>
  )
}

export default AdminCourseRequests
