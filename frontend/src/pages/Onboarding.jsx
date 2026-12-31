import { useMemo, useState } from 'react'
import { Navigate, useNavigate } from 'react-router-dom'
import { useQuery } from '@tanstack/react-query'
import {
  ArrowLeft, ArrowRight, Check, GraduationCap, Loader2,
} from 'lucide-react'
import { useAuth } from '../stores/authStore'
import { getCourses, getRecommendedMappings } from '../lib/eunoData'
import { getStudentCourseIds } from '../lib/studentData'
import { APPWRITE_NAME_MAX_LENGTH, getAccountNameError } from '../lib/accountName'
import { Button } from '../components/ui/Button'
import { Input } from '../components/ui/Input'
import { Card } from '../components/ui/Card'
import { CourseCatalogPicker } from '../components/CourseCatalogPicker'
import {
  FACULTY_OF_SCIENCE_DISCIPLINES,
  ONBOARDING_LEVELS,
  ONBOARDING_SEMESTERS,
  findDisciplineByName,
} from '../config/disciplines'

function initialForm(user) {
  const isAdmin = user?.isAdmin
  const accountName = user?.email?.split('@')[0]
  const name = user?.full_name && user.full_name !== accountName ? user.full_name : ''
  const discipline = isAdmin ? 'Computer Science' : user?.discipline || ''
  const matched = findDisciplineByName(discipline)

  return {
    full_name: name,
    username: user?.username && user.username !== user.full_name ? user.username : '',
    discipline,
    disciplineSlug: isAdmin ? 'computer-science' : user?.disciplineSlug || matched?.slug || '',
    level: isAdmin ? '200L' : user?.level || '',
    semester: isAdmin ? '1st Semester' : user?.semester || '',
  }
}

export function Onboarding() {
  const navigate = useNavigate()
  const {
    user, completeOnboarding, sendVerification, logout,
  } = useAuth()
  const [formData, setFormData] = useState(() => initialForm(user))
  const [step, setStep] = useState(1)
  const [selectedIds, setSelectedIds] = useState(null)
  const [requestSubmitted, setRequestSubmitted] = useState(false)
  const [error, setError] = useState('')
  const [verificationError, setVerificationError] = useState('')
  const [isSaving, setIsSaving] = useState(false)
  const [isSaved, setIsSaved] = useState(false)
  const [isSendingVerification, setIsSendingVerification] = useState(false)

  const {
    data: courses = [],
    isLoading: isLoadingCourses,
    isError: hasCoursesError,
    error: coursesError,
    refetch: refetchCourses,
  } = useQuery({ queryKey: ['courses'], queryFn: getCourses })

  const {
    data: recommendedRows = [],
    isLoading: isLoadingRecommended,
    isError: hasRecommendedError,
    error: recommendedError,
    refetch: refetchRecommended,
  } = useQuery({ queryKey: ['recommended-courses'], queryFn: getRecommendedMappings })

  const {
    data: savedCourseIds = [],
    isLoading: isLoadingSelections,
    isError: hasSelectionsError,
    error: selectionsError,
  } = useQuery({
    queryKey: ['student-course-ids', user?.$id],
    queryFn: () => getStudentCourseIds(user.$id),
    enabled: Boolean(user?.$id),
  })

  const selectedCourseIds = useMemo(
    () => selectedIds ?? savedCourseIds,
    [selectedIds, savedCourseIds]
  )

  if (!user?.$id) return <Navigate to="/login" replace />
  if (user.onboardingComplete && !isSaved) return <Navigate to="/dashboard" replace />

  const handleChange = (event) => {
    const { name, value } = event.target
    setFormData((current) => {
      if (name === 'discipline') {
        const matched = findDisciplineByName(value)
        return { ...current, discipline: value, disciplineSlug: matched?.slug || '' }
      }
      return { ...current, [name]: value }
    })
    setError('')
  }

  const validateProfile = () => {
    const nameError = getAccountNameError(formData.full_name)
    if (nameError) return nameError
    if (formData.username.trim().length < 2) return 'Enter a username with at least 2 characters.'
    if (!formData.disciplineSlug) return 'Choose your discipline from the list.'
    if (!formData.level) return 'Choose your current level.'
    if (!formData.semester) return 'Choose your current semester.'
    return ''
  }

  const continueToCourses = (event) => {
    event.preventDefault()
    const validationError = validateProfile()
    if (validationError) {
      setError(validationError)
      return
    }
    if (hasCoursesError || hasRecommendedError || hasSelectionsError) {
      setError(
        coursesError?.message
        || recommendedError?.message
        || selectionsError?.message
        || 'Could not load courses. Try again.'
      )
      return
    }
    setError('')
    setStep(2)
  }

  const toggleCourse = (courseId) => {
    setSelectedIds((current) => {
      const selected = new Set(current ?? savedCourseIds)
      if (selected.has(courseId)) selected.delete(courseId)
      else selected.add(courseId)
      return [...selected]
    })
  }

  const finishOnboarding = async () => {
    if (selectedCourseIds.length === 0 && !requestSubmitted) {
      setError('Choose at least one course or request a missing course to continue.')
      return
    }

    setIsSaving(true)
    setError('')
    try {
      await completeOnboarding({
        profile: {
          ...formData,
          full_name: formData.full_name.trim(),
          username: formData.username.trim(),
          program: formData.discipline,
          discipline: formData.discipline,
          disciplineSlug: formData.disciplineSlug,
        },
        courseIds: selectedCourseIds,
      })
      setIsSaved(true)
    } catch (saveError) {
      setError(saveError.message || 'Could not save your onboarding details. Try again.')
      setIsSaving(false)
      return
    }
    setIsSaving(false)
    await finishVerification()
  }

  const finishVerification = async () => {
    setIsSendingVerification(true)
    setVerificationError('')
    try {
      await sendVerification()
    } catch (sendError) {
      setVerificationError(sendError.message || 'Your details are saved, but we could not send the verification email.')
      setIsSendingVerification(false)
      return
    }

    try {
      await logout()
      setIsSendingVerification(false)
      navigate(
        `/login?registered=true&verificationSent=true&email=${encodeURIComponent(user.email)}`,
        { replace: true }
      )
    } catch (logoutError) {
      setVerificationError(`Verification email sent, but sign-out failed: ${logoutError.message || 'try signing out and back in.'}`)
      setIsSendingVerification(false)
    }
  }

  if (isSaved) {
    return (
      <div className="min-h-screen flex items-center justify-center p-4 bg-slate-950">
        <Card variant="strong" padding="lg" className="w-full max-w-lg text-center space-y-5">
          <span className="mx-auto flex h-14 w-14 items-center justify-center rounded-full bg-cyan-500/15 text-cyan-300">
            <Check size={26} aria-hidden="true" />
          </span>
          <h1 className="text-2xl font-bold text-white">Your study profile is ready</h1>
          {verificationError ? (
            <>
              <p className="text-sm text-rose-300" role="alert">{verificationError}</p>
              <Button fullWidth loading={isSendingVerification} onClick={finishVerification}>
                Send verification email again
              </Button>
              <Button variant="secondary" fullWidth onClick={() => navigate('/dashboard')}>
                Continue to Euno
              </Button>
            </>
          ) : (
            <>
              <p className="text-sm text-slate-300">Your email is verified before you sign in.</p>
              <Button fullWidth loading={isSendingVerification} onClick={finishVerification}>
                Send verification email
              </Button>
            </>
          )}
        </Card>
      </div>
    )
  }

  const isLoadingStepTwo = isLoadingCourses || isLoadingRecommended || isLoadingSelections
  const hasStepTwoError = hasCoursesError || hasRecommendedError || hasSelectionsError
  const canFinish = selectedCourseIds.length > 0 || requestSubmitted

  return (
    <main className="min-h-screen flex items-center justify-center px-4 py-8 bg-slate-950">
      <div className="w-full max-w-3xl space-y-5">
        <header className="text-center space-y-2">
          <div className="mx-auto flex h-12 w-12 items-center justify-center rounded-2xl border border-cyan-400/20 bg-cyan-400/10 text-cyan-300">
            <GraduationCap size={24} aria-hidden="true" />
          </div>
          <h1 className="text-2xl sm:text-3xl font-bold text-white">
            {step === 1 ? 'Set up your study profile' : 'Choose your courses'}
          </h1>
          <p className="text-sm text-slate-400">
            {step === 1
              ? 'Tell us what you study so Euno can suggest the right courses.'
              : `Recommended ${formData.level} courses for ${formData.discipline}, plus the full catalog for carry-over and cross-department courses.`}
          </p>
        </header>

        <div className="grid grid-cols-2 gap-2" aria-label="Onboarding progress">
          <div className={`rounded-lg px-4 py-2 text-center text-sm ${step === 1 ? 'bg-cyan-500/15 text-cyan-200' : 'bg-white/5 text-slate-400'}`}>
            Your details
          </div>
          <div className={`rounded-lg px-4 py-2 text-center text-sm ${step === 2 ? 'bg-cyan-500/15 text-cyan-200' : 'bg-white/5 text-slate-400'}`}>
            Course selection
          </div>
        </div>

        <Card variant="strong" padding="lg">
          {step === 1 ? (
            <form onSubmit={continueToCourses} className="space-y-5">
              <div className="grid gap-5 sm:grid-cols-2">
                <Input
                  label="Full name"
                  name="full_name"
                  value={formData.full_name}
                  onChange={handleChange}
                  autoComplete="name"
                  maxLength={APPWRITE_NAME_MAX_LENGTH}
                  required
                />
                <Input
                  label="Username"
                  name="username"
                  value={formData.username}
                  onChange={handleChange}
                  autoComplete="username"
                  required
                />
              </div>

              <label className="block text-sm font-medium text-slate-300">
                Discipline
                <select
                  name="discipline"
                  value={formData.discipline}
                  onChange={handleChange}
                  required
                  className="mt-2 w-full rounded-lg border border-slate-700/50 bg-slate-950/60 px-4 py-3 text-sm text-white focus:border-cyan-400 focus:ring-2 focus:ring-cyan-400/60"
                >
                  <option value="">Select your discipline</option>
                  {FACULTY_OF_SCIENCE_DISCIPLINES.map((discipline) => (
                    <option key={discipline.slug} value={discipline.name}>{discipline.name}</option>
                  ))}
                </select>
                <span className="mt-2 block text-xs text-slate-400">
                  Choose from the BSc Faculty of Science disciplines. You can add your university later from your profile.
                </span>
              </label>

              <div className="grid gap-5 sm:grid-cols-2">
                <label className="block text-sm font-medium text-slate-300">
                  Level
                  <select
                    name="level"
                    value={formData.level}
                    onChange={handleChange}
                    required
                    className="mt-2 w-full rounded-lg border border-slate-700/50 bg-slate-950/60 px-4 py-3 text-sm text-white focus:border-cyan-400 focus:ring-2 focus:ring-cyan-400/60"
                  >
                    <option value="">Select level</option>
                    {ONBOARDING_LEVELS.map((level) => (
                      <option key={level} value={level}>{level.replace('L', ' Level')}</option>
                    ))}
                  </select>
                </label>
                <label className="block text-sm font-medium text-slate-300">
                  Semester
                  <select
                    name="semester"
                    value={formData.semester}
                    onChange={handleChange}
                    required
                    className="mt-2 w-full rounded-lg border border-slate-700/50 bg-slate-950/60 px-4 py-3 text-sm text-white focus:border-cyan-400 focus:ring-2 focus:ring-cyan-400/60"
                  >
                    <option value="">Select semester</option>
                    {ONBOARDING_SEMESTERS.map((semester) => (
                      <option key={semester} value={semester}>{semester}</option>
                    ))}
                  </select>
                </label>
              </div>

              {error && <p className="text-sm text-rose-300" role="alert">{error}</p>}
              <Button type="submit" fullWidth rightIcon={ArrowRight}>See recommended courses</Button>
            </form>
          ) : (
            <div className="space-y-5">
              {isLoadingStepTwo && (
                <div className="flex items-center justify-center gap-2 py-10 text-slate-300">
                  <Loader2 size={18} className="animate-spin" aria-hidden="true" />
                  Loading courses
                </div>
              )}
              {hasStepTwoError && (
                <div className="space-y-3 rounded-xl border border-rose-400/30 bg-rose-400/5 p-4 text-sm text-rose-200" role="alert">
                  <p>
                    {coursesError?.message
                      || recommendedError?.message
                      || selectionsError?.message
                      || 'Could not load courses.'}
                  </p>
                  <Button
                    variant="secondary"
                    size="sm"
                    onClick={() => {
                      if (hasCoursesError) refetchCourses()
                      if (hasRecommendedError) refetchRecommended()
                    }}
                  >
                    Try again
                  </Button>
                </div>
              )}
              {!isLoadingStepTwo && !hasStepTwoError && (
                <>
                  <CourseCatalogPicker
                    courses={courses}
                    recommendedRows={recommendedRows}
                    selectedIds={selectedCourseIds}
                    onToggle={toggleCourse}
                    disciplineSlug={formData.disciplineSlug}
                    disciplineName={formData.discipline}
                    level={formData.level}
                    semester={formData.semester}
                    onRequestCreated={() => setRequestSubmitted(true)}
                  />
                  <p className="text-sm text-slate-400">
                    {selectedCourseIds.length} selected
                    {requestSubmitted ? ' · Course request submitted' : ''}
                    {' '}· {canFinish
                      ? 'Your choices will appear in My Courses.'
                      : 'Select at least one course or request a missing course to continue.'}
                  </p>
                </>
              )}

              {error && <p className="text-sm text-rose-300" role="alert">{error}</p>}
              <div className="flex flex-col-reverse gap-3 sm:flex-row sm:justify-between">
                <Button variant="secondary" onClick={() => { setError(''); setStep(1) }} leftIcon={ArrowLeft}>
                  Back to details
                </Button>
                <Button
                  loading={isSaving || isSendingVerification}
                  disabled={isLoadingStepTwo || hasStepTwoError || !canFinish}
                  onClick={finishOnboarding}
                  rightIcon={ArrowRight}
                >
                  Save and verify email
                </Button>
              </div>
            </div>
          )}
        </Card>
      </div>
    </main>
  )
}
