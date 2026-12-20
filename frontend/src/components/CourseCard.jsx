import { useNavigate } from 'react-router-dom'
import { BookOpen, Sparkles } from 'lucide-react'

export function CourseCard({ course }) {
  const navigate = useNavigate()
  const topicCount = course.topic_count || course.topics?.length || 0
  const courseIdentifier = course.code || course.id

  const handleCardClick = () => {
    navigate(`/courses/${courseIdentifier}`)
  }

  const handleAskAIClick = (e) => {
    e.stopPropagation()
    navigate(`/chat?prompt=${encodeURIComponent(`I am studying ${course.code}: ${course.title}. Can you explain the key concepts and quiz me?`)}`)
  }

  return (
    <div
      onClick={handleCardClick}
      className="sf-course-card relative p-5 sm:p-6 rounded-2xl bg-slate-900/75 border border-white/10 hover:border-cyan-500/40 backdrop-blur-xl transition-all duration-200 hover:-translate-y-1 hover:shadow-xl hover:shadow-cyan-500/10 flex flex-col justify-between group cursor-pointer overflow-hidden"
      role="article"
      aria-label={`${course.code}: ${course.title}`}
    >
      {/* Top Discipline Accent Bar */}
      <div className="sf-course-card__accent" />

      <div className="space-y-3">
        {/* Top Header: Code & Discipline Pill */}
        <div className="flex items-center justify-between gap-2 pt-1">
          <h3 className="font-extrabold text-xl text-white group-hover:text-cyan-300 transition-colors tracking-tight">
            {course.code}
          </h3>
          {course.discipline && (
            <span className="sf-course-card__discipline">
              {course.discipline.name}
            </span>
          )}
        </div>

        {/* Title & Description */}
        <div className="space-y-1">
          <h4 className="font-bold text-sm text-slate-100 group-hover:text-white transition-colors leading-snug">
            {course.title}
          </h4>
          <p className="text-xs text-slate-400 line-clamp-2 leading-relaxed">
            {course.description || 'Master key principles, structured reading notes, and guided university exam exercises.'}
          </p>
        </div>
      </div>

      {/* Card Footer */}
      <div className="sf-course-card__footer flex items-center justify-between pt-4 mt-3 border-t border-white/5 text-xs">
        <span className="flex items-center gap-1.5 text-slate-400 font-medium">
          <BookOpen size={14} className="text-cyan-400" />
          <span>{topicCount} topics</span>
        </span>

        <div className="flex items-center gap-2">
          <button
            type="button"
            onClick={handleAskAIClick}
            className="sf-course-card__ask-ai inline-flex items-center gap-1 px-2.5 py-1 rounded-lg text-xs font-semibold bg-cyan-500/10 hover:bg-cyan-500/20 text-cyan-300 border border-cyan-500/30 transition-all cursor-pointer"
            title={`Launch AI Tutor for ${course.code}`}
          >
            <Sparkles size={12} className="text-cyan-400" />
            <span>Ask AI</span>
          </button>

          <span className="inline-flex items-center gap-1 font-semibold text-slate-400 group-hover:text-cyan-400 transition-colors">
            <span>Open course</span>
          </span>
        </div>
      </div>
    </div>
  )
}
export default CourseCard