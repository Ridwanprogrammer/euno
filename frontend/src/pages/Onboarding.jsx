import { useMemo, useState } from 'react'
import { Navigate, useNavigate } from 'react-router-dom'
import { useQuery } from '@tanstack/react-query'
import {
  ArrowLeft, ArrowRight, Check, GraduationCap, Loader2, Search,
} from 'lucide-react'
import { useAuth } from '../stores/authStore'
import { APP_CONFIG } from '../config/AppConfig'
import { getCourses } from '../lib/eunoData'
import { getCatalogMatches } from '../lib/academicOnboarding'
import { getStudentCourseIds } from '../lib/studentData'
import { APPWRITE_NAME_MAX_LENGTH, getAccountNameError } from '../lib/accountName'
import { Button } from '../components/ui/Button'
import { Input } from '../components/ui/Input'
import { Card } from '../components/ui/Card'

const UNIVERSITIES = [
  'Abia State University',
  'Abubakar Tafawa Balewa University',
  'Adekunle Ajasin University',
  'Afe Babalola University',
  'Ahmadu Bello University',
  'Akwa Ibom State University',
  'Ambrose Alli University',
  'Babcock University',
  'Bayero University Kano',
  'Bells University of Technology',
  'Benue State University',
  'Bingham University',
  'Bowen University',
  'Caleb University',
  'Caritas University',
  'Chrisland University',
  'Covenant University',
  'Crawford University',
  'Delta State University',
  'Ebonyi State University',
  'Edwin Clark University',
  'Ekiti State University',
  'Enugu State University of Science and Technology',
  'Federal University of Agriculture, Abeokuta',
  'Federal University of Technology, Akure',
  'Federal University of Technology, Minna',
  'Federal University of Technology, Owerri',
  'Federal University, Birnin Kebbi',
  'Federal University, Dutse',
  'Federal University, Dutsin-Ma',
  'Federal University, Gusau',
  'Federal University, Kashere',
  'Federal University, Lafia',
  'Federal University, Lokoja',
  'Federal University, Otuoke',
  'Federal University, Wukari',
  'Godfrey Okoye University',
  'Imo State University',
  'Kaduna State University',
  'Kano University of Science and Technology',
  'Kogi State University',
  'Kwara State University',
  'Lagos State University',
  'Landmark University',
  'Lead City University',
  'Madonna University',
  'Michael Okpara University of Agriculture',
  'Nasarawa State University',
  'National Open University of Nigeria',
  'Niger Delta University',
  'Nile University of Nigeria',
  'Nnamdi Azikiwe University',
  'Obafemi Awolowo University',
  'Ondo State University of Science and Technology',
  'Osun State University',
  'Pan-Atlantic University',
  'Redeemer’s University',
  'Rivers State University',
  'Tai Solarin University of Education',
  'University of Abuja',
  'University of Benin',
  'University of Calabar',
  'University of Ibadan',
  'University of Ilorin',
  'University of Jos',
  'University of Lagos',
  'University of Maiduguri',
  'University of Nigeria, Nsukka',
  'University of Port Harcourt',
  'University of Uyo',
  'Usmanu Danfodiyo University',
  'Other',
]

const LEVELS = ['100L', '200L', '300L', '400L', '500L', '600L']
const SEMESTERS = ['1st Semester', '2nd Semester']

function initialForm(user) {
  const isAdmin = user?.isAdmin
  const accountName = user?.email?.split('@')[0]
  const name = user?.full_name && user.full_name !== accountName ? user.full_name : ''

  return {
    full_name: name,
    username: user?.username && user.username !== user.full_name ? user.username : '',
    university: isAdmin ? APP_CONFIG.institution.name : user?.university || '',
    otherUniversity: '',
    program: isAdmin ? APP_CONFIG.institution.program : user?.program || user?.department || '',
    level: isAdmin ? APP_CONFIG.institution.level : user?.level || '',
    semester: isAdmin ? APP_CONFIG.institution.semester : user?.semester || '',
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
    data: savedCourseIds = [],
    isLoading: isLoadingSelections,
    isError: hasSelectionsError,
    error: selectionsError,
  } = useQuery({
    queryKey: ['student-course-ids', user?.$id],
    queryFn: () => getStudentCourseIds(user.$id),
    enabled: Boolean(user?.$id),
  })

  const matchingCourses = useMemo(
    () => getCatalogMatches(courses, formData.level, formData.semester),
    [courses, formData.level, formData.semester]
  )
  const selectedCourseIds = selectedIds ?? savedCourseIds

  if (!user?.$id) return <Navigate to="/login" replace />
  if (user.onboardingComplete && !isSaved) return <Navigate to="/dashboard" replace />

  const handleChange = (event) => {
    setFormData((current) => ({ ...current, [event.target.name]: event.target.value }))
    setError('')
  }

  const resolvedUniversity = formData.university === 'Other'
    ? formData.otherUniversity.trim()
    : formData.university.trim()

  const validateProfile = () => {
    const nameError = getAccountNameError(formData.full_name)
    if (nameError) return nameError
    if (formData.username.trim().length < 2) return 'Enter a username with at least 2 characters.'
    if (!resolvedUniversity) return 'Choose a university or enter its name under Other.'
    if (!formData.program.trim()) return 'Enter your course or program.'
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
    if (hasCoursesError || hasSelectionsError) {
      setError(coursesError?.message || selectionsError?.message || 'Could not load courses. Try again.')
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
    if (selectedCourseIds.length === 0) {
      setError('Choose at least one course to continue.')
      return
    }

    setIsSaving(true)
    setError('')
    try {
      await completeOnboarding({
        profile: {
          ...formData,
          university: resolvedUniversity,
          full_name: formData.full_name.trim(),
          username: formData.username.trim(),
          program: formData.program.trim(),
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
      return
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
              ? 'Tell us what you study so Euno can shape your workspace.'
              : `Courses in the Euno catalog matching ${formData.level} and ${formData.semester}.`}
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

              <div>
                <Input
                  label="University"
                  name="university"
                  value={formData.university}
                  onChange={handleChange}
                  list="nigerian-universities"
                  autoComplete="organization"
                  placeholder="Search or type your university"
                  hint="Choose a listed university or type its name. Select Other to enter an unlisted university."
                  required
                />
                <datalist id="nigerian-universities">
                  {UNIVERSITIES.map((university) => <option key={university} value={university} />)}
                </datalist>
                {formData.university === 'Other' && (
                  <div className="mt-4">
                    <Input
                      label="University name"
                      name="otherUniversity"
                      value={formData.otherUniversity}
                      onChange={handleChange}
                      placeholder="Enter your university"
                      required
                    />
                  </div>
                )}
              </div>

              <Input
                label="Course or program"
                name="program"
                value={formData.program}
                onChange={handleChange}
                autoComplete="organization-title"
                placeholder="For example, B.Sc Computer Science"
                required
              />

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
                    {LEVELS.map((level) => <option key={level} value={level}>{level.replace('L', ' Level')}</option>)}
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
                    {SEMESTERS.map((semester) => <option key={semester} value={semester}>{semester}</option>)}
                  </select>
                </label>
              </div>

              {error && <p className="text-sm text-rose-300" role="alert">{error}</p>}
              <Button type="submit" fullWidth rightIcon={ArrowRight}>See matching courses</Button>
            </form>
          ) : (
            <div className="space-y-5">
              <div className="rounded-xl border border-cyan-400/20 bg-cyan-400/5 p-4 text-sm text-slate-300">
                <strong className="text-cyan-200">Catalog matches, not a verified curriculum.</strong>
                <span className="ml-1">These courses match your selected level and semester in Euno. They have not been verified against your university or program.</span>
              </div>

              {(isLoadingCourses || isLoadingSelections) && (
                <div className="flex items-center justify-center gap-2 py-10 text-slate-300">
                  <Loader2 size={18} className="animate-spin" aria-hidden="true" />
                  Loading catalog matches
                </div>
              )}
              {(hasCoursesError || hasSelectionsError) && (
                <div className="space-y-3 rounded-xl border border-rose-400/30 bg-rose-400/5 p-4 text-sm text-rose-200" role="alert">
                  <p>{coursesError?.message || selectionsError?.message || 'Could not load course matches.'}</p>
                  <Button variant="secondary" size="sm" onClick={() => refetchCourses()}>Try again</Button>
                </div>
              )}
              {!isLoadingCourses && !isLoadingSelections && !hasCoursesError && !hasSelectionsError && (
                <>
                  {matchingCourses.length === 0 ? (
                    <div className="rounded-xl border border-white/10 bg-white/[0.03] p-6 text-center">
                      <Search size={22} className="mx-auto mb-2 text-slate-400" aria-hidden="true" />
                      <p className="font-semibold text-white">No catalog courses match those details yet.</p>
                      <p className="mt-1 text-sm text-slate-400">You can go back and change your level or semester.</p>
                    </div>
                  ) : (
                    <div className="grid gap-3 sm:grid-cols-2">
                      {matchingCourses.map((course) => {
                        const selected = selectedCourseIds.includes(course.id)
                        return (
                          <button
                            key={course.id}
                            type="button"
                            onClick={() => toggleCourse(course.id)}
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
                                <span className="mt-2 block text-xs text-slate-400">{course.level} · {course.semester}</span>
                              </span>
                              <span className={`flex h-6 w-6 shrink-0 items-center justify-center rounded-md border ${selected ? 'border-cyan-300 bg-cyan-400 text-slate-950' : 'border-slate-500 text-transparent'}`}>
                                <Check size={15} aria-hidden="true" />
                              </span>
                            </span>
                          </button>
                        )
                      })}
                    </div>
                  )}
                  <p className="text-sm text-slate-400">
                    {selectedCourseIds.length} selected · Your choices will appear in My Courses.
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
                  disabled={isLoadingCourses || isLoadingSelections || hasCoursesError || hasSelectionsError || matchingCourses.length === 0}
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
