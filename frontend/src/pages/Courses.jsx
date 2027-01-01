import { useState } from 'react'
import { useQuery, useQueryClient } from '@tanstack/react-query'
import {
  getStudentCourses, getDisciplines, getCourses, getRecommendedMappings,
} from '../lib/eunoData'
import { getMyCourseRequests } from '../lib/courseRequests'
import { saveStudentCourses } from '../lib/studentData'
import { CourseCard } from '../components/CourseCard'
import { CourseCatalogPicker } from '../components/CourseCatalogPicker'
import {
  Search, X, Cpu, Briefcase, FlaskConical, GraduationCap, BookOpen, SearchX,
  Plus, PlusCircle, Clock,
} from 'lucide-react'
import { useAuth } from '../stores/authStore'
import {
  ONBOARDING_SEMESTERS,
  findDisciplineBySlug,
  findDisciplineByName,
} from '../config/disciplines'

const disciplineIcons = {
  'Computer Science': <Cpu size={15} className="sf-discipline-icon" />,
  'Mathematics': <GraduationCap size={15} className="sf-discipline-icon" />,
  'Entrepreneurship': <Briefcase size={15} className="sf-discipline-icon" />,
  'Practicum': <FlaskConical size={15} className="sf-discipline-icon" />,
  'Physics': <FlaskConical size={15} className="sf-discipline-icon" />,
  'Chemistry': <FlaskConical size={15} className="sf-discipline-icon" />,
}

const statusStyles = {
  pending: 'bg-amber-500/15 text-amber-300 border-amber-400/30',
  approved: 'bg-emerald-500/15 text-emerald-300 border-emerald-400/30',
  added: 'bg-emerald-500/15 text-emerald-300 border-emerald-400/30',
  rejected: 'bg-rose-500/15 text-rose-300 border-rose-400/30',
}

export function Courses() {
  const { user } = useAuth()
  const queryClient = useQueryClient()
  const [searchQuery, setSearchQuery] = useState('')
  const [selectedDiscipline, setSelectedDiscipline] = useState('all')
  const [panel, setPanel] = useState(null)
  const [isSaving, setIsSaving] = useState(false)
  const [saveError, setSaveError] = useState('')

  const { data: courses = [], isLoading } = useQuery({
    queryKey: ['student-courses', user?.$id],
    queryFn: () => getStudentCourses(user?.$id),
  })

  const { data: catalogCourses = [] } = useQuery({
    queryKey: ['courses'],
    queryFn: getCourses,
  })

  const { data: recommendedRows = [] } = useQuery({
    queryKey: ['recommended-courses'],
    queryFn: getRecommendedMappings,
  })

  const { data: requests = [] } = useQuery({
    queryKey: ['course-requests', user?.$id],
    queryFn: () => getMyCourseRequests(user?.$id),
    enabled: Boolean(user?.$id),
  })

  const { data: disciplines = [] } = useQuery({
    queryKey: ['disciplines'],
    queryFn: getDisciplines,
  })

  const disciplineName = user?.discipline
    || findDisciplineBySlug(user?.disciplineSlug)?.name
    || findDisciplineByName(user?.program)?.name
    || user?.program
    || ''
  const disciplineSlug = user?.disciplineSlug
    || findDisciplineByName(disciplineName)?.slug
    || ''
  const semester = ONBOARDING_SEMESTERS.includes(user?.semester)
    ? user.semester
    : user?.semester || '1st Semester'

  const selectedIds = courses.map((course) => course.id)

  const invalidateCourseQueries = async () => {
    await Promise.all([
      queryClient.invalidateQueries({ queryKey: ['student-courses', user?.$id] }),
      queryClient.invalidateQueries({ queryKey: ['student-course-ids', user?.$id] }),
      queryClient.invalidateQueries({ queryKey: ['dashboard-topics'] }),
    ])
  }

  const handleToggleCourse = async (courseId) => {
    if (!user?.$id || isSaving) return
    const nextIds = selectedIds.includes(courseId)
      ? selectedIds.filter((id) => id !== courseId)
      : [...selectedIds, courseId]
    setIsSaving(true)
    setSaveError('')
    try {
      await saveStudentCourses(user.$id, nextIds)
      await invalidateCourseQueries()
    } catch (error) {
      setSaveError(error?.message || 'Could not update your courses. Try again.')
    } finally {
      setIsSaving(false)
    }
  }

  const filtered = courses
    .filter((c) => {
      if (
        searchQuery &&
        !String(c.code || '').toLowerCase().includes(searchQuery.toLowerCase()) &&
        !String(c.title || '').toLowerCase().includes(searchQuery.toLowerCase())
      ) {
        return false
      }
      if (selectedDiscipline !== 'all' && c.discipline?.slug !== selectedDiscipline) {
        return false
      }
      return true
    })
    .sort((a, b) => a.code.localeCompare(b.code))

  const handleClearSearch = () => setSearchQuery('')

  if (isLoading) {
    return (
      <div className="sf-courses-page p-4 sm:p-6 lg:p-8 max-w-7xl mx-auto space-y-6 animate-pulse">
        <div className="sf-courses-skeleton-banner h-28 rounded-2xl bg-slate-900/60 border border-white/5" />
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {[...Array(6)].map((_, i) => (
            <div key={`skeleton-${i}`} className="sf-courses-skeleton-card h-64 rounded-2xl bg-slate-900/50 border border-white/5" />
          ))}
        </div>
      </div>
    )
  }

  return (
    <div className="sf-courses-page p-4 sm:p-6 lg:p-8 max-w-7xl mx-auto space-y-6">
      <div className="sf-page-heading">
        <h1>My courses</h1>
        <p>Your selected courses and everything inside them.</p>
      </div>

      <div className="flex flex-wrap items-center gap-2">
        <button
          type="button"
          onClick={() => setPanel((current) => (current === 'add' ? null : 'add'))}
          aria-expanded={panel === 'add'}
          className="inline-flex items-center gap-2 rounded-xl border border-cyan-500/30 bg-cyan-500/10 px-4 py-2.5 text-xs font-bold text-cyan-200 hover:bg-cyan-500/20 transition-colors cursor-pointer"
        >
          <Plus size={15} aria-hidden="true" />
          Add courses
        </button>
        <button
          type="button"
          onClick={() => setPanel((current) => (current === 'request' ? null : 'request'))}
          aria-expanded={panel === 'request'}
          className="inline-flex items-center gap-2 rounded-xl border border-white/10 bg-white/5 px-4 py-2.5 text-xs font-bold text-slate-200 hover:bg-white/10 transition-colors cursor-pointer"
        >
          <PlusCircle size={15} aria-hidden="true" />
          Request a course
        </button>
      </div>

      {saveError && (
        <p className="text-sm text-rose-300" role="alert">{saveError}</p>
      )}

      {panel && (
        <section className="rounded-3xl border border-white/10 bg-slate-900/75 p-5 sm:p-6 shadow-xl space-y-4">
          <div className="flex items-center justify-between gap-3">
            <div>
              <h2 className="text-base font-extrabold text-white">
                {panel === 'request' ? 'Request a missing course' : 'Add courses from the catalog'}
              </h2>
              <p className="text-xs text-slate-400">
                Your current selections are ticked. Untick a course to remove it, or tick another to add it.
              </p>
            </div>
            <button
              type="button"
              onClick={() => setPanel(null)}
              className="rounded-lg p-1.5 text-slate-400 hover:bg-white/10 hover:text-white"
              aria-label="Close course catalog"
            >
              <X size={17} aria-hidden="true" />
            </button>
          </div>
          <CourseCatalogPicker
            key={panel}
            courses={catalogCourses}
            recommendedRows={recommendedRows}
            selectedIds={selectedIds}
            onToggle={handleToggleCourse}
            disciplineSlug={disciplineSlug}
            disciplineName={disciplineName}
            level={user?.level || ''}
            semester={semester}
            browseInitiallyOpen={panel === 'add'}
            showRequestInitially={panel === 'request'}
            onRequestCreated={() => {
              queryClient.invalidateQueries({ queryKey: ['course-requests', user?.$id] })
            }}
          />
        </section>
      )}

      {/* Search & Filter Header Card */}
      <div className="sf-courses-toolbar p-5 sm:p-6 rounded-3xl bg-slate-900/75 border border-white/10 backdrop-blur-xl shadow-xl space-y-4">
        {/* Search Bar */}
        <div className="relative">
          <Search size={18} className="absolute left-4 top-1/2 -translate-y-1/2 text-cyan-400 pointer-events-none" />
          <input
            type="text"
            id="course-search-input"
            className="sf-courses-search w-full pl-11 pr-10 py-3 rounded-2xl bg-slate-950/70 border border-white/10 text-white placeholder-slate-400 text-sm focus:border-cyan-400 focus:ring-2 focus:ring-cyan-400/60 transition-all"
            placeholder="Search by course code (e.g. CSC 202) or title..."
            value={searchQuery}
            aria-label="Search courses"
            onChange={(e) => setSearchQuery(e.target.value)}
          />
          {searchQuery && (
            <button
              type="button"
              id="course-search-clear"
              className="absolute right-3.5 top-1/2 -translate-y-1/2 text-slate-400 hover:text-white p-1 rounded-lg hover:bg-white/10 transition-colors cursor-pointer"
              onClick={handleClearSearch}
              aria-label="Clear search query"
            >
              <X size={16} />
            </button>
          )}
        </div>

        {/* Filter Pills & Summary Counter */}
        <div className="flex flex-wrap items-center justify-between gap-3 pt-1">
          <div className="sf-courses-filterbar flex flex-wrap items-center gap-2">
            <button
              type="button"
              onClick={() => setSelectedDiscipline('all')}
              aria-pressed={selectedDiscipline === 'all'}
              className={`sf-course-filter ${selectedDiscipline === 'all' ? 'is-active' : ''}`}
            >
              All Disciplines
            </button>
            {disciplines.filter((d) => courses.some((c) => c.discipline?.id === d.id)).map((d) => {
              const isActive = selectedDiscipline === d.slug
              return (
                <button
                  key={d.id}
                  type="button"
                  onClick={() => setSelectedDiscipline(d.slug)}
                  aria-pressed={isActive}
                  className={`sf-course-filter ${isActive ? 'is-active' : ''}`}
                >
                  {disciplineIcons[d.name] || <BookOpen size={14} />}
                  <span>{d.name}</span>
                </button>
              )
            })}
          </div>

          <span className="sf-courses-count text-xs font-semibold text-slate-400">
            Showing <strong>{filtered.length}</strong> of {courses.length} {courses.length === 1 ? 'course' : 'courses'}
          </span>
        </div>
      </div>

      {/* Courses Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6" id="courses-container">
        {filtered.length === 0 ? (
          <div className="sf-courses-empty col-span-full p-12 sm:p-16 rounded-3xl bg-slate-900/40 border border-dashed border-white/10 text-center space-y-3">
            <SearchX size={48} className="mx-auto text-slate-500 opacity-60" />
            <h3 className="font-extrabold text-white text-lg">
              {courses.length === 0 ? 'No courses in your list yet' : 'No courses found'}
            </h3>
            <p className="text-xs text-slate-400 max-w-sm mx-auto">
              {courses.length === 0
                ? 'Add courses from the Euno catalog, including carry-over or cross-department courses, or request a missing course.'
                : `No course matches "${searchQuery}". Try adjusting your keywords or clearing the active discipline filter.`}
            </p>
            {courses.length === 0 ? (
              <button
                type="button"
                onClick={() => setPanel('add')}
                className="mt-2 inline-flex items-center gap-2 px-4 py-2 rounded-xl bg-cyan-500/10 text-cyan-300 border border-cyan-500/30 text-xs font-bold hover:bg-cyan-500/20 transition-all cursor-pointer"
              >
                <Plus size={14} aria-hidden="true" />
                <span>Add courses</span>
              </button>
            ) : (
              <button
                type="button"
                onClick={() => {
                  setSearchQuery('')
                  setSelectedDiscipline('all')
                }}
                className="mt-2 inline-flex items-center gap-2 px-4 py-2 rounded-xl bg-cyan-500/10 text-cyan-300 border border-cyan-500/30 text-xs font-bold hover:bg-cyan-500/20 transition-all cursor-pointer"
              >
                <span>Reset Filters</span>
              </button>
            )}
          </div>
        ) : (
          filtered.map((course) => (
            <CourseCard
              key={course.id}
              course={course}
              onRemove={isSaving ? undefined : () => handleToggleCourse(course.id)}
            />
          ))
        )}
      </div>

      {requests.length > 0 && (
        <section className="rounded-3xl border border-white/10 bg-slate-900/60 p-5 sm:p-6 space-y-3" aria-label="Your course requests">
          <div className="flex items-center gap-2">
            <Clock size={16} className="text-cyan-300" aria-hidden="true" />
            <h2 className="text-sm font-extrabold text-white">Your course requests</h2>
          </div>
          <div className="grid gap-2 sm:grid-cols-2">
            {requests.map((request) => (
              <div
                key={request.id}
                className="flex items-start justify-between gap-3 rounded-xl border border-white/10 bg-white/[0.03] p-3"
              >
                <div className="min-w-0">
                  <p className="text-xs font-bold text-cyan-300">{request.code}</p>
                  <p className="truncate text-sm font-semibold text-white">{request.title}</p>
                  <p className="text-xs text-slate-400">
                    {[request.level, request.semester].filter(Boolean).join(' · ') || 'Level not set'}
                  </p>
                </div>
                <span className={`shrink-0 rounded-full border px-2 py-0.5 text-[10px] font-bold capitalize ${statusStyles[request.status] || statusStyles.pending}`}>
                  {request.status}
                </span>
              </div>
            ))}
          </div>
        </section>
      )}
    </div>
  )
}
export default Courses
