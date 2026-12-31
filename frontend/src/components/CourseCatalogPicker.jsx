import { useMemo, useState } from 'react'
import {
  Check,
  Loader2,
  PlusCircle,
  Search,
  Send,
  Sparkles,
  X,
} from 'lucide-react'
import { useAuth } from '../stores/authStore'
import { createCourseRequest } from '../lib/courseRequests'
import {
  getRecommendedCourses,
  hasRecommendedCourses,
  isCatalogCourseInList,
  normalizeSemester,
  searchCatalogCourses,
} from '../lib/academicOnboarding'
import { ONBOARDING_LEVELS, ONBOARDING_SEMESTERS } from '../config/disciplines'

function CourseOption({ course, selected, onToggle }) {
  return (
    <button
      type="button"
      onClick={() => onToggle(course.id)}
      aria-pressed={selected}
      className={`rounded-xl border p-4 text-left transition-colors focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-cyan-300 ${
        selected
          ? 'border-cyan-400/60 bg-cyan-400/10'
          : 'border-white/10 bg-white/[0.03] hover:border-white/25'
      }`}
    >
      <span className="flex items-start justify-between gap-3">
        <span>
          <span className="block text-xs font-semibold text-cyan-300">{course.code}</span>
          <span className="mt-1 block font-semibold text-white">{course.title}</span>
          <span className="mt-2 block text-xs text-slate-400">
            {course.level} · {course.semester} · {course.credits ?? 3} units
          </span>
        </span>
        <span
          className={`flex h-6 w-6 shrink-0 items-center justify-center rounded-md border ${
            selected
              ? 'border-cyan-300 bg-cyan-400 text-slate-950'
              : 'border-slate-500 text-transparent'
          }`}
        >
          <Check size={15} aria-hidden="true" />
        </span>
      </span>
    </button>
  )
}

/**
 * Shared catalog experience used during onboarding and from My Courses.
 * Shows recommended courses (with a semester switch), full catalog search
 * including carry-over/cross-department courses, and a missing-course request form.
 */
export function CourseCatalogPicker({
  courses = [],
  recommendedRows = [],
  selectedIds = [],
  onToggle,
  disciplineSlug = '',
  disciplineName = '',
  level = '',
  semester = '',
  showRequestInitially = false,
  browseInitiallyOpen = false,
  onRequestCreated,
}) {
  const { user } = useAuth()
  const [viewSemester, setViewSemester] = useState(semester || '1st Semester')
  const [browseOpen, setBrowseOpen] = useState(browseInitiallyOpen)
  const [query, setQuery] = useState('')
  const [filterLevel, setFilterLevel] = useState('')
  const [filterSemester, setFilterSemester] = useState('')
  const [requestOpen, setRequestOpen] = useState(showRequestInitially)
  const [requestForm, setRequestForm] = useState(() => ({
    code: '',
    title: '',
    level: level || '',
    semester: semester || '1st Semester',
    note: '',
  }))
  const [requestError, setRequestError] = useState('')
  const [requestSuccess, setRequestSuccess] = useState('')
  const [isSubmittingRequest, setIsSubmittingRequest] = useState(false)

  const hasAnyRecommendations = useMemo(
    () => hasRecommendedCourses(recommendedRows, disciplineSlug),
    [recommendedRows, disciplineSlug]
  )

  const recommended = useMemo(
    () => getRecommendedCourses(courses, recommendedRows, disciplineSlug, level, viewSemester),
    [courses, recommendedRows, disciplineSlug, level, viewSemester]
  )

  const catalogResults = useMemo(
    () => searchCatalogCourses(courses, { query, level: filterLevel, semester: filterSemester }),
    [courses, query, filterLevel, filterSemester]
  )

  const isSelected = (course) => isCatalogCourseInList(course, selectedIds)

  const handleRequestChange = (event) => {
    setRequestForm((current) => ({ ...current, [event.target.name]: event.target.value }))
    setRequestError('')
    setRequestSuccess('')
  }

  const submitRequest = async (event) => {
    event.preventDefault()
    setRequestError('')
    setRequestSuccess('')
    setIsSubmittingRequest(true)
    try {
      const request = await createCourseRequest(user, {
        code: requestForm.code,
        title: requestForm.title,
        level: requestForm.level,
        semester: requestForm.semester,
        discipline: disciplineName,
        note: requestForm.note,
      })
      setRequestSuccess(`${request.code} has been requested. We will review it and add it to the catalog if it fits.`)
      setRequestForm((current) => ({ ...current, code: '', title: '', note: '' }))
      onRequestCreated?.(request)
    } catch (error) {
      setRequestError(error?.message || 'Could not submit your course request. Try again.')
    } finally {
      setIsSubmittingRequest(false)
    }
  }

  const openRequestForm = () => {
    setRequestOpen(true)
    setRequestError('')
    setRequestSuccess('')
  }

  return (
    <div className="space-y-5">
      <div className="rounded-xl border border-cyan-400/20 bg-cyan-400/5 p-4 text-sm text-slate-300">
        <strong className="text-cyan-200">Catalog recommendations, not a verified curriculum.</strong>
        <span className="ml-1">
          Recommended courses follow the NUC CCMAS 2023 Computing core/common structure. Your university may place or add courses differently.
        </span>
      </div>

      <section className="space-y-3" aria-label="Recommended courses">
        <div className="flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
          <div>
            <h3 className="text-sm font-bold text-white">
              Recommended for {disciplineName || 'your discipline'}
            </h3>
            <p className="text-xs text-slate-400">
              {level || 'Your level'} · {viewSemester}
            </p>
          </div>
          <div
            className="inline-flex rounded-lg border border-white/10 bg-white/[0.03] p-0.5"
            role="group"
            aria-label="View courses by semester"
          >
            {ONBOARDING_SEMESTERS.map((option) => (
              <button
                key={option}
                type="button"
                onClick={() => setViewSemester(option)}
                aria-pressed={normalizeSemester(viewSemester) === normalizeSemester(option)}
                className={`rounded-md px-3 py-1.5 text-xs font-semibold transition-colors ${
                  normalizeSemester(viewSemester) === normalizeSemester(option)
                    ? 'bg-cyan-500/20 text-cyan-200'
                    : 'text-slate-400 hover:text-white'
                }`}
              >
                {option}
              </button>
            ))}
          </div>
        </div>

        {!hasAnyRecommendations ? (
          <div className="rounded-xl border border-white/10 bg-white/[0.03] p-6 text-center space-y-3">
            <Search size={22} className="mx-auto text-slate-400" aria-hidden="true" />
            <div>
              <p className="font-semibold text-white">
                No recommended courses for {disciplineName || 'this discipline'} yet.
              </p>
              <p className="mt-1 text-sm text-slate-400">
                Use the full catalog below for carry-over or cross-department courses, or request a missing course.
              </p>
            </div>
          </div>
        ) : recommended.length === 0 ? (
          <div className="rounded-xl border border-white/10 bg-white/[0.03] p-6 text-center space-y-2">
            <p className="font-semibold text-white">
              No recommended courses for {level || 'this level'} · {viewSemester} yet.
            </p>
            <p className="text-sm text-slate-400">
              Try the other semester, browse the full catalog, or request a missing course.
            </p>
          </div>
        ) : (
          <div className="grid gap-3 sm:grid-cols-2">
            {recommended.map((course) => (
              <CourseOption
                key={course.id || course.code}
                course={course}
                selected={isSelected(course)}
                onToggle={onToggle}
              />
            ))}
          </div>
        )}
      </section>

      <section className="space-y-3 border-t border-white/10 pt-5" aria-label="Browse catalog">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <div>
            <h3 className="flex items-center gap-2 text-sm font-bold text-white">
              <Sparkles size={15} className="text-cyan-300" aria-hidden="true" />
              Browse all courses
            </h3>
            <p className="text-xs text-slate-400">
              Add carry-over courses or courses outside your department (for example MTH201 for Computer Science).
            </p>
          </div>
          <button
            type="button"
            onClick={() => setBrowseOpen((open) => !open)}
            aria-expanded={browseOpen}
            className="inline-flex items-center gap-2 rounded-lg border border-white/15 bg-white/5 px-3 py-2 text-xs font-semibold text-slate-200 hover:bg-white/10"
          >
            {browseOpen ? <X size={14} aria-hidden="true" /> : <Search size={14} aria-hidden="true" />}
            {browseOpen ? 'Hide search' : 'Open catalog search'}
          </button>
        </div>

        {browseOpen && (
          <div className="space-y-4 rounded-xl border border-white/10 bg-white/[0.02] p-4">
            <div className="grid gap-3 sm:grid-cols-[minmax(0,1fr)_130px_160px]">
              <div className="relative">
                <Search size={16} className="pointer-events-none absolute left-3 top-1/2 -translate-y-1/2 text-slate-400" aria-hidden="true" />
                <input
                  type="search"
                  value={query}
                  onChange={(event) => setQuery(event.target.value)}
                  placeholder="Search by course code or title..."
                  aria-label="Search the full course catalog"
                  className="w-full rounded-lg border border-slate-700/60 bg-slate-950/60 py-2.5 pl-9 pr-3 text-sm text-white placeholder-slate-500 focus:border-cyan-400 focus:ring-2 focus:ring-cyan-400/40"
                />
              </div>
              <select
                value={filterLevel}
                onChange={(event) => setFilterLevel(event.target.value)}
                aria-label="Filter catalog by level"
                className="rounded-lg border border-slate-700/60 bg-slate-950/60 px-3 py-2.5 text-sm text-white focus:border-cyan-400 focus:ring-2 focus:ring-cyan-400/40"
              >
                <option value="">All levels</option>
                {ONBOARDING_LEVELS.map((item) => (
                  <option key={item} value={item}>{item}</option>
                ))}
              </select>
              <select
                value={filterSemester}
                onChange={(event) => setFilterSemester(event.target.value)}
                aria-label="Filter catalog by semester"
                className="rounded-lg border border-slate-700/60 bg-slate-950/60 px-3 py-2.5 text-sm text-white focus:border-cyan-400 focus:ring-2 focus:ring-cyan-400/40"
              >
                <option value="">All semesters</option>
                {ONBOARDING_SEMESTERS.map((item) => (
                  <option key={item} value={item}>{item}</option>
                ))}
              </select>
            </div>

            {catalogResults.length === 0 ? (
              <div className="rounded-lg border border-white/10 bg-white/[0.02] p-5 text-center space-y-2">
                <p className="text-sm font-semibold text-white">No catalog course matches that search.</p>
                <p className="text-xs text-slate-400">
                  If you are taking this course, request it and you will still be able to continue.
                </p>
                <button
                  type="button"
                  onClick={openRequestForm}
                  className="inline-flex items-center gap-2 rounded-lg border border-cyan-400/30 bg-cyan-500/10 px-3 py-2 text-xs font-semibold text-cyan-200 hover:bg-cyan-500/20"
                >
                  <PlusCircle size={14} aria-hidden="true" /> Request a missing course
                </button>
              </div>
            ) : (
              <>
                <div className="grid max-h-96 gap-3 overflow-y-auto pr-1 sm:grid-cols-2">
                  {catalogResults.map((course) => (
                    <CourseOption
                      key={course.id || course.code}
                      course={course}
                      selected={isSelected(course)}
                      onToggle={onToggle}
                    />
                  ))}
                </div>
                <p className="text-xs text-slate-400">
                  Showing {catalogResults.length} catalog {catalogResults.length === 1 ? 'course' : 'courses'}
                </p>
              </>
            )}
          </div>
        )}
      </section>

      <section className="space-y-3 border-t border-white/10 pt-5" aria-label="Request a missing course">
        {!requestOpen ? (
          <div className="flex flex-wrap items-center justify-between gap-3">
            <div>
              <h3 className="text-sm font-bold text-white">Can&apos;t find your course?</h3>
              <p className="text-xs text-slate-400">
                Request a missing course and keep going — you do not have to wait for it to be added.
              </p>
            </div>
            <button
              type="button"
              onClick={openRequestForm}
              className="inline-flex items-center gap-2 rounded-lg border border-white/15 bg-white/5 px-3 py-2 text-xs font-semibold text-slate-200 hover:bg-white/10"
            >
              <PlusCircle size={14} aria-hidden="true" /> Request a missing course
            </button>
          </div>
        ) : (
          <form onSubmit={submitRequest} className="space-y-4 rounded-xl border border-white/10 bg-white/[0.02] p-4">
            <div className="flex items-start justify-between gap-3">
              <div>
                <h3 className="text-sm font-bold text-white">Request a missing course</h3>
                <p className="text-xs text-slate-400">
                  Tell us the course code and title. We review requests and add suitable courses to the catalog.
                </p>
              </div>
              <button
                type="button"
                onClick={() => setRequestOpen(false)}
                className="rounded-md p-1 text-slate-400 hover:bg-white/10 hover:text-white"
                aria-label="Close course request form"
              >
                <X size={16} aria-hidden="true" />
              </button>
            </div>

            <div className="grid gap-4 sm:grid-cols-2">
              <label className="block text-xs font-medium text-slate-300">
                Course code
                <input
                  name="code"
                  value={requestForm.code}
                  onChange={handleRequestChange}
                  placeholder="e.g. MTH201"
                  required
                  maxLength={20}
                  className="mt-1.5 w-full rounded-lg border border-slate-700/60 bg-slate-950/60 px-3 py-2.5 text-sm text-white placeholder-slate-500 focus:border-cyan-400 focus:ring-2 focus:ring-cyan-400/40"
                />
              </label>
              <label className="block text-xs font-medium text-slate-300">
                Course title
                <input
                  name="title"
                  value={requestForm.title}
                  onChange={handleRequestChange}
                  placeholder="e.g. Mathematical Methods I"
                  required
                  maxLength={200}
                  className="mt-1.5 w-full rounded-lg border border-slate-700/60 bg-slate-950/60 px-3 py-2.5 text-sm text-white placeholder-slate-500 focus:border-cyan-400 focus:ring-2 focus:ring-cyan-400/40"
                />
              </label>
              <label className="block text-xs font-medium text-slate-300">
                Level
                <select
                  name="level"
                  value={requestForm.level}
                  onChange={handleRequestChange}
                  className="mt-1.5 w-full rounded-lg border border-slate-700/60 bg-slate-950/60 px-3 py-2.5 text-sm text-white focus:border-cyan-400 focus:ring-2 focus:ring-cyan-400/40"
                >
                  <option value="">Select level</option>
                  {ONBOARDING_LEVELS.map((item) => (
                    <option key={item} value={item}>{item}</option>
                  ))}
                </select>
              </label>
              <label className="block text-xs font-medium text-slate-300">
                Semester
                <select
                  name="semester"
                  value={requestForm.semester}
                  onChange={handleRequestChange}
                  className="mt-1.5 w-full rounded-lg border border-slate-700/60 bg-slate-950/60 px-3 py-2.5 text-sm text-white focus:border-cyan-400 focus:ring-2 focus:ring-cyan-400/40"
                >
                  <option value="">Select semester</option>
                  {ONBOARDING_SEMESTERS.map((item) => (
                    <option key={item} value={item}>{item}</option>
                  ))}
                </select>
              </label>
            </div>
            <label className="block text-xs font-medium text-slate-300">
              Note (optional)
              <textarea
                name="note"
                value={requestForm.note}
                onChange={handleRequestChange}
                rows={2}
                maxLength={1000}
                placeholder="Any details that help us understand the course"
                className="mt-1.5 w-full rounded-lg border border-slate-700/60 bg-slate-950/60 px-3 py-2.5 text-sm text-white placeholder-slate-500 focus:border-cyan-400 focus:ring-2 focus:ring-cyan-400/40"
              />
            </label>
            {requestError && <p className="text-xs text-rose-300" role="alert">{requestError}</p>}
            {requestSuccess && <p className="text-xs text-emerald-300" role="status">{requestSuccess}</p>}
            <div className="flex justify-end">
              <button
                type="submit"
                disabled={isSubmittingRequest}
                className="inline-flex items-center gap-2 rounded-lg bg-cyan-500 px-4 py-2 text-xs font-bold text-slate-950 hover:bg-cyan-400 disabled:cursor-not-allowed disabled:opacity-60"
              >
                {isSubmittingRequest ? (
                  <Loader2 size={14} className="animate-spin" aria-hidden="true" />
                ) : (
                  <Send size={14} aria-hidden="true" />
                )}
                Submit request
              </button>
            </div>
          </form>
        )}
        {!requestOpen && (requestError || requestSuccess) && (
          <p className={`text-xs ${requestError ? 'text-rose-300' : 'text-emerald-300'}`} role="status">
            {requestError || requestSuccess}
          </p>
        )}
      </section>
    </div>
  )
}

export default CourseCatalogPicker
