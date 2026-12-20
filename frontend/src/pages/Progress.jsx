import { useQuery } from '@tanstack/react-query'
import { getCourses, getAllTopics } from '../lib/eunoData'
import { useAuth } from '../stores/authStore'
import { Link } from 'react-router-dom'
import { BookOpen, ArrowRight } from 'lucide-react'
import { PageLoading } from '../components/ui/LoadingState'

function Ring({ value }) {
  const pct = Math.max(0, Math.min(100, value || 0))
  return (
    <div className="sf-progress-ring" style={{ '--pct': `${pct * 3.6}deg` }} role="img" aria-label={`${pct}% complete`}>
      <div><strong>{pct}%</strong><span>complete</span></div>
    </div>
  )
}

function isTopicComplete(topic) {
  const progress = topic.user_progress
  return Boolean(
    progress &&
    (progress.completed || progress.status === 'completed' || progress.completion_percentage === 100)
  )
}

export function ProgressPage() {
  const { user } = useAuth()
  const { data: courses = [], isLoading } = useQuery({
    queryKey: ['courses'],
    queryFn: getCourses,
  })
  const { data: topics = [] } = useQuery({
    queryKey: ['progress-topics'],
    queryFn: async () => getAllTopics(user?.$id),
  })

  const completed = topics.filter(isTopicComplete).length
  const total = topics.length || 1
  const pct = Math.round((completed / total) * 100)

  if (isLoading) return <PageLoading label="Calculating your progress…" />

  return (
    <div className="sf-progress-page">
      <div className="sf-page-heading">
        <h1>Progress</h1>
        <p>An honest view of what you have finished and what is left.</p>
      </div>

      <div className="sf-progress-hero">
        <Ring value={pct} />
        <div>
          <h2>{courses.length} courses in your workspace</h2>
          <p>{topics.length} topics available across those courses. {completed} marked complete so far.</p>
          <Link to="/courses" className="sf-btn-primary">Continue studying <ArrowRight size={15} /></Link>
        </div>
      </div>

      <div className="sf-progress-grid">
        {courses.map((c) => {
          const courseTopics = topics.filter((t) => t.course_code === c.code)
          const done = courseTopics.filter(isTopicComplete).length
          const coursePct = courseTopics.length ? Math.round((done / courseTopics.length) * 100) : 0
          return (
            <Link to={`/courses/${c.code}`} className="sf-progress-card" key={c.id || c.code}>
              <span className="sf-progress-card-icon"><BookOpen size={19} /></span>
              <div>
                <strong>{c.code}</strong>
                <span>{c.title || c.discipline?.name || 'Course'}</span>
              </div>
              <div className="sf-progress-bar"><span style={{ width: `${coursePct}%` }} /></div>
              <small>{done} of {courseTopics.length} topics complete</small>
            </Link>
          )
        })}
      </div>

    </div>
  )
}

export default ProgressPage
