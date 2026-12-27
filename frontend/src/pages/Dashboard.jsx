import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { useQuery } from '@tanstack/react-query'
import { getStudentCourses, getAllTopics } from '../lib/eunoData'
import { useAuth } from '../stores/authStore'
import { getSemesterEvents } from '../components/layout/TopBar'
import { WorkspaceLoading } from '../components/ui/LoadingState'
import {
  ArrowRight, BookOpen, FileText, Sparkles, Bot, Calendar, TrendingUp, ChevronRight,
} from 'lucide-react'

function StatTile({ value, label, icon: Icon }) {
  return (
    <div className="sf-stat-tile">
      <div className="sf-stat-tile-main">
        <span className="sf-stat-tile-icon"><Icon size={17} strokeWidth={1.7} aria-hidden="true" /></span>
        <strong>{value}</strong>
      </div>
      <span className="sf-stat-tile-label">{label}</span>
    </div>
  )
}

export function Dashboard() {
  const { user } = useAuth()
  const [lastVisited, setLastVisited] = useState(null)

  useEffect(() => {
    try {
      const stored = localStorage.getItem('sf_last_visited_topic')
      if (stored) setLastVisited(JSON.parse(stored))
    } catch { /* ignore */ }
  }, [])

  const { data: courses = [], isLoading: coursesLoading } = useQuery({
    queryKey: ['student-courses', user?.$id],
    queryFn: () => getStudentCourses(user?.$id),
  })

  const { data: topics = [] } = useQuery({
    queryKey: ['dashboard-topics'],
    queryFn: async () => getAllTopics(user?.$id),
  })

  const completed = topics.filter((t) => t.user_progress?.is_completed || t.user_progress?.completion_percentage === 100).length
  const completion = topics.length ? Math.round((completed / topics.length) * 100) : 0
  const upcoming = getSemesterEvents().filter((e) => e.date > new Date()).sort((a, b) => a.date - b.date).slice(0, 3)

  if (coursesLoading) return <WorkspaceLoading />

  return (
    <div className="sf-dashboard-page">
      <section className="sf-dash-hero">
        <div className="sf-dash-hero-copy">
          <p className="sf-page-kicker">
            Good {(() => { const h = new Date().getHours(); if (h < 12) return 'morning'; if (h < 17) return 'afternoon'; return 'evening'; })()},{' '}
            {user?.isAdmin ? 'White Dragon' : (user?.full_name || user?.username || 'Ridwan').split(' ')[0]}
          </p>
          <h2>Learn. Grow. Achieve.</h2>
          <p>Continue a lesson, review a course, or ask for help with a problem.</p>
          <div className="sf-dash-actions">
            <Link to="/chat" className="sf-btn-primary">Start an AI study session <ArrowRight size={15} /></Link>
            <Link to="/courses" className="sf-btn-outline">Browse courses</Link>
          </div>
        </div>
        <div className="sf-dash-stats">
          <StatTile value={courses.length} label="My courses" icon={BookOpen} />
          <StatTile value={topics.length} label="Topics available" icon={FileText} />
          <StatTile value={upcoming.length} label="Upcoming dates" icon={Calendar} />
          <StatTile value={`${completion}%`} label="Topics completed" icon={TrendingUp} />
        </div>
      </section>

      <div className="sf-dash-grid">
        <section className="sf-dash-card sf-dash-continue">
          <div className="sf-dash-card-head">
            <h3>Continue learning</h3>
            <Link to="/courses">View all <ChevronRight size={14} /></Link>
          </div>
          {lastVisited ? (
            <Link to={`/courses/${lastVisited.courseCode}/topics/${lastVisited.topicId}/learn`} className="sf-continue-item">
              <span className="sf-continue-icon"><BookOpen size={20} /></span>
              <span className="sf-continue-copy">
                <small>{lastVisited.courseCode}</small>
                <strong>{lastVisited.topicTitle}</strong>
              </span>
              <span className="sf-continue-cta">Continue <ArrowRight size={15} /></span>
            </Link>
          ) : (
            <div className="sf-continue-empty">
              <p>Pick up where you left off. Your last opened topic will appear here.</p>
              <Link to="/courses" className="sf-btn-outline">Choose a course</Link>
            </div>
          )}
        </section>

        <section className="sf-dash-card">
          <div className="sf-dash-card-head"><h3>Quick access</h3></div>
          <div className="sf-quick-list">
            <Link to="/chat"><span><Bot size={17} /></span> Ask AI Tutor <ChevronRight size={15} /></Link>
            <Link to="/notes"><span><FileText size={17} /></span> Open notes <ChevronRight size={15} /></Link>
            <Link to="/glossary"><span><Sparkles size={17} /></span> Explore glossary <ChevronRight size={15} /></Link>
            <Link to="/calendar"><span><Calendar size={17} /></span> View calendar <ChevronRight size={15} /></Link>
          </div>
        </section>

        <section className="sf-dash-card">
          <div className="sf-dash-card-head">
            <h3>Upcoming</h3>
            <Link to="/calendar">Calendar <ChevronRight size={14} /></Link>
          </div>
          <div className="sf-upcoming-list">
            {upcoming.map((event) => (
              <div key={event.title} className="sf-upcoming-item">
                <span className="sf-upcoming-date">{event.date.toLocaleDateString('en-US', { month: 'short', day: 'numeric' })}</span>
                <span>{event.title}</span>
              </div>
            ))}
          </div>
        </section>

        <section className="sf-dash-card">
          <div className="sf-dash-card-head">
            <h3>Your courses</h3>
            <Link to="/courses">View all <ChevronRight size={14} /></Link>
          </div>
          <div className="sf-dash-course-list">
            {courses.map((course) => (
              <Link to={`/courses/${course.code}`} key={course.id || course.code}>
                <strong>{course.code}</strong>
                <span>{course.title || course.discipline?.name}</span>
                <ArrowRight size={14} />
              </Link>
            ))}
          </div>
        </section>
      </div>
    </div>
  )
}

export default Dashboard
