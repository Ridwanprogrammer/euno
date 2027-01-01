import { useEffect, useRef, useState } from 'react'
import { Camera, Loader2, Save, School, Trash2 } from 'lucide-react'
import { useAuth } from '../stores/authStore'
import {
  deleteStudentAvatarFile,
  uploadStudentAvatar,
  validateAvatarFile,
} from '../lib/studentData'
import { getAccountNameError, APPWRITE_NAME_MAX_LENGTH } from '../lib/accountName'
import { StudentAvatar } from '../components/StudentAvatar'
import {
  FACULTY_OF_SCIENCE_DISCIPLINES,
  ONBOARDING_LEVELS,
  ONBOARDING_SEMESTERS,
  findDisciplineByName,
  findDisciplineBySlug,
} from '../config/disciplines'
import { UNIVERSITY_GROUPS, OTHER_UNIVERSITY, isListedUniversity } from '../config/universities'

function initialForm(user) {
  const legacyDiscipline = findDisciplineBySlug(user?.disciplineSlug)?.name
    || findDisciplineByName(user?.discipline)?.name
    || findDisciplineByName(user?.program)?.name
    || user?.discipline
    || ''
  const matched = findDisciplineByName(legacyDiscipline)
  return {
    full_name: user?.full_name || '',
    username: user?.username || '',
    university: user?.university || '',
    discipline: legacyDiscipline,
    disciplineSlug: user?.disciplineSlug || matched?.slug || '',
    level: user?.level || '',
    semester: user?.semester || '',
  }
}

export function Profile() {
  const { user, updateProfile } = useAuth()
  const [form, setForm] = useState(() => initialForm(user))
  const [avatarFile, setAvatarFile] = useState(null)
  const [avatarPreview, setAvatarPreview] = useState('')
  const [removeAvatar, setRemoveAvatar] = useState(false)
  const [avatarError, setAvatarError] = useState('')
  const [error, setError] = useState('')
  const [success, setSuccess] = useState('')
  const [isSaving, setIsSaving] = useState(false)
  const fileInputRef = useRef(null)

  useEffect(() => {
    return () => {
      if (avatarPreview) URL.revokeObjectURL(avatarPreview)
    }
  }, [avatarPreview])

  const handleChange = (event) => {
    const { name, value } = event.target
    setForm((current) => {
      if (name === 'discipline') {
        const matched = findDisciplineByName(value)
        return { ...current, discipline: value, disciplineSlug: matched?.slug || '' }
      }
      return { ...current, [name]: value }
    })
    setError('')
    setSuccess('')
  }

  const handleAvatarSelect = (event) => {
    const file = event.target.files?.[0]
    event.target.value = ''
    if (!file) return
    const validationError = validateAvatarFile(file)
    if (validationError) {
      setAvatarError(validationError)
      return
    }
    setAvatarError('')
    setAvatarFile(file)
    setRemoveAvatar(false)
    if (avatarPreview) URL.revokeObjectURL(avatarPreview)
    setAvatarPreview(URL.createObjectURL(file))
  }

  const handleRemoveAvatar = () => {
    setAvatarFile(null)
    if (avatarPreview) URL.revokeObjectURL(avatarPreview)
    setAvatarPreview('')
    setRemoveAvatar(true)
    setAvatarError('')
  }

  const handleSave = async (event) => {
    event.preventDefault()
    const nameError = getAccountNameError(form.full_name)
    if (nameError) { setError(nameError); return }
    if (form.username.trim().length < 2) { setError('Enter a username with at least 2 characters.'); return }
    if (!form.disciplineSlug) { setError('Choose your discipline from the list.'); return }
    if (!form.level) { setError('Choose your current level.'); return }
    if (!form.semester) { setError('Choose your current semester.'); return }

    setIsSaving(true)
    setError('')
    setSuccess('')
    setAvatarError('')
    const oldAvatarId = user?.avatarFileId || ''
    let nextAvatarFileId = removeAvatar ? '' : oldAvatarId

    try {
      if (avatarFile) {
        const uploaded = await uploadStudentAvatar(user.$id, avatarFile)
        nextAvatarFileId = uploaded.$id
      }
      await updateProfile({
        full_name: form.full_name.trim(),
        username: form.username.trim(),
        university: form.university.trim(),
        discipline: form.discipline,
        disciplineSlug: form.disciplineSlug,
        level: form.level,
        semester: form.semester,
        avatarFileId: nextAvatarFileId,
      })
      if (oldAvatarId && oldAvatarId !== nextAvatarFileId) {
        await deleteStudentAvatarFile(oldAvatarId)
      }
      setAvatarFile(null)
      setRemoveAvatar(false)
      setAvatarPreview('')
      setSuccess('Your profile has been updated.')
    } catch (saveError) {
      setError(saveError?.message || 'Could not save your profile. Try again.')
    } finally {
      setIsSaving(false)
    }
  }

  const currentAvatarFileId = removeAvatar ? '' : user?.avatarFileId || ''
  const showImagePreview = Boolean(avatarPreview)
  const displayName = form.full_name || user?.username || 'Student'

  return (
    <div className="sf-profile-page mx-auto max-w-3xl space-y-6 p-4 sm:p-6 lg:p-8">
      <div className="sf-page-heading">
        <h1>Profile</h1>
        <p>Your photo, study details and optional university.</p>
      </div>

      <form onSubmit={handleSave} className="space-y-6 rounded-3xl border border-white/10 bg-slate-900/75 p-5 sm:p-6 shadow-xl">
        <section className="flex flex-col gap-4 sm:flex-row sm:items-center">
          <div className="relative flex h-24 w-24 shrink-0 items-center justify-center overflow-hidden rounded-full border border-white/15 bg-cyan-500/15 text-2xl font-extrabold text-cyan-200">
            {showImagePreview ? (
              <img src={avatarPreview} alt="Selected profile preview" className="h-full w-full object-cover" />
            ) : (
              <StudentAvatar
                user={{ ...user, avatarFileId: currentAvatarFileId }}
                name={displayName}
                size={96}
                style={{ borderRadius: '9999px' }}
              />
            )}
          </div>
          <div className="space-y-2">
            <h2 className="text-sm font-bold text-white">Profile picture</h2>
            <p className="text-xs text-slate-400">JPG, PNG, WebP or GIF, up to 5 MB. Initials are shown until you add a photo.</p>
            <div className="flex flex-wrap gap-2">
              <button
                type="button"
                onClick={() => fileInputRef.current?.click()}
                className="inline-flex items-center gap-2 rounded-lg border border-cyan-500/30 bg-cyan-500/10 px-3 py-2 text-xs font-semibold text-cyan-200 hover:bg-cyan-500/20"
              >
                <Camera size={14} aria-hidden="true" /> Upload photo
              </button>
              {(currentAvatarFileId || avatarFile) && (
                <button
                  type="button"
                  onClick={handleRemoveAvatar}
                  className="inline-flex items-center gap-2 rounded-lg border border-white/15 bg-white/5 px-3 py-2 text-xs font-semibold text-slate-200 hover:bg-white/10"
                >
                  <Trash2 size={14} aria-hidden="true" /> Remove
                </button>
              )}
            </div>
            <input
              ref={fileInputRef}
              type="file"
              accept="image/jpeg,image/png,image/webp,image/gif"
              className="hidden"
              onChange={handleAvatarSelect}
            />
            {avatarError && <p className="text-xs text-rose-300" role="alert">{avatarError}</p>}
          </div>
        </section>

        <section className="grid gap-4 border-t border-white/10 pt-5 sm:grid-cols-2">
          <label className="block text-xs font-medium text-slate-300">
            Full name
            <input
              name="full_name"
              value={form.full_name}
              onChange={handleChange}
              autoComplete="name"
              maxLength={APPWRITE_NAME_MAX_LENGTH}
              required
              className="mt-1.5 w-full rounded-lg border border-slate-700/60 bg-slate-950/60 px-3 py-2.5 text-sm text-white placeholder-slate-500 focus:border-cyan-400 focus:ring-2 focus:ring-cyan-400/40"
            />
          </label>
          <label className="block text-xs font-medium text-slate-300">
            Username
            <input
              name="username"
              value={form.username}
              onChange={handleChange}
              autoComplete="username"
              required
              className="mt-1.5 w-full rounded-lg border border-slate-700/60 bg-slate-950/60 px-3 py-2.5 text-sm text-white placeholder-slate-500 focus:border-cyan-400 focus:ring-2 focus:ring-cyan-400/40"
            />
          </label>
          <label className="block text-xs font-medium text-slate-300 sm:col-span-2">
            Discipline
            <select
              name="discipline"
              value={form.discipline}
              onChange={handleChange}
              required
              className="mt-1.5 w-full rounded-lg border border-slate-700/60 bg-slate-950/60 px-3 py-2.5 text-sm text-white focus:border-cyan-400 focus:ring-2 focus:ring-cyan-400/40"
            >
              <option value="">Select your discipline</option>
              {FACULTY_OF_SCIENCE_DISCIPLINES.map((discipline) => (
                <option key={discipline.slug} value={discipline.name}>{discipline.name}</option>
              ))}
              {form.discipline && !form.disciplineSlug && (
                <option value={form.discipline}>{form.discipline}</option>
              )}
            </select>
          </label>
          <label className="block text-xs font-medium text-slate-300">
            Level
            <select
              name="level"
              value={form.level}
              onChange={handleChange}
              required
              className="mt-1.5 w-full rounded-lg border border-slate-700/60 bg-slate-950/60 px-3 py-2.5 text-sm text-white focus:border-cyan-400 focus:ring-2 focus:ring-cyan-400/40"
            >
              <option value="">Select level</option>
              {ONBOARDING_LEVELS.map((level) => (
                <option key={level} value={level}>{level.replace('L', ' Level')}</option>
              ))}
              {form.level && !ONBOARDING_LEVELS.includes(form.level) && (
                <option value={form.level}>{form.level}</option>
              )}
            </select>
          </label>
          <label className="block text-xs font-medium text-slate-300">
            Semester
            <select
              name="semester"
              value={form.semester}
              onChange={handleChange}
              required
              className="mt-1.5 w-full rounded-lg border border-slate-700/60 bg-slate-950/60 px-3 py-2.5 text-sm text-white focus:border-cyan-400 focus:ring-2 focus:ring-cyan-400/40"
            >
              <option value="">Select semester</option>
              {ONBOARDING_SEMESTERS.map((semester) => (
                <option key={semester} value={semester}>{semester}</option>
              ))}
              {form.semester && !ONBOARDING_SEMESTERS.includes(form.semester) && (
                <option value={form.semester}>{form.semester}</option>
              )}
            </select>
          </label>
          {!user?.university && (
            <div className="flex items-start gap-2.5 rounded-xl border border-cyan-500/25 bg-cyan-500/10 p-3 text-xs text-slate-300 sm:col-span-2">
              <School size={16} className="mt-0.5 shrink-0 text-cyan-300" aria-hidden="true" />
              <p>
                <strong className="text-white">Recommended:</strong> add your university. It is optional and helps Euno keep academic details aligned with your school.
              </p>
            </div>
          )}
          <label className="block text-xs font-medium text-slate-300 sm:col-span-2">
            University <span className="font-normal text-slate-500">(optional)</span>
            <select
              name="university"
              value={form.university}
              onChange={handleChange}
              className="mt-1.5 w-full rounded-lg border border-slate-700/60 bg-slate-950/60 px-3 py-2.5 text-sm text-white focus:border-cyan-400 focus:ring-2 focus:ring-cyan-400/40"
            >
              <option value="">Select your university</option>
              {form.university && !isListedUniversity(form.university) && form.university !== OTHER_UNIVERSITY && (
                <option value={form.university}>{form.university}</option>
              )}
              {UNIVERSITY_GROUPS.map((group) => (
                <optgroup key={group.label} label={group.label}>
                  {group.universities.map((university) => (
                    <option key={university} value={university}>{university}</option>
                  ))}
                </optgroup>
              ))}
              <option value={OTHER_UNIVERSITY}>{OTHER_UNIVERSITY}</option>
            </select>
          </label>
        </section>

        {error && <p className="text-sm text-rose-300" role="alert">{error}</p>}
        {success && <p className="text-sm text-emerald-300" role="status">{success}</p>}
        <div className="flex justify-end">
          <button
            type="submit"
            disabled={isSaving}
            className="inline-flex items-center gap-2 rounded-xl bg-cyan-500 px-5 py-2.5 text-xs font-bold text-slate-950 hover:bg-cyan-400 disabled:cursor-not-allowed disabled:opacity-60"
          >
            {isSaving ? <Loader2 size={15} className="animate-spin" aria-hidden="true" /> : <Save size={15} aria-hidden="true" />}
            Save profile
          </button>
        </div>
      </form>
    </div>
  )
}

export default Profile
