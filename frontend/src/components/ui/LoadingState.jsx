import { Loader2, BookOpen, LayoutDashboard } from 'lucide-react'

function Line({ className = '' }) {
  return <div className={`sf-load-shimmer ${className}`} aria-hidden="true" />
}

/** Shown while the dashboard's courses are being fetched. */
export function WorkspaceLoading() {
  return (
    <div className="sf-load-page" role="status" aria-live="polite" aria-busy="true">
      <div className="sf-load-hero">
        <div className="sf-load-hero-copy">
          <span className="sf-load-kicker"><LayoutDashboard size={13} aria-hidden="true" /> Your workspace</span>
          <Line className="sf-load-title" />
          <Line className="sf-load-subtitle" />
          <div className="sf-load-actions">
            <Line className="sf-load-button" />
            <Line className="sf-load-button sf-load-button--short" />
          </div>
        </div>
        <div className="sf-load-tiles">
          {[0, 1, 2, 3].map((i) => <Line key={i} className="sf-load-tile" />)}
        </div>
      </div>

      <div className="sf-load-section">
        <div className="sf-load-section-head">
          <Line className="sf-load-section-title" />
          <Line className="sf-load-section-note" />
        </div>
        <div className="sf-load-grid">
          {[0, 1, 2].map((i) => (
            <div className="sf-load-card" key={i}>
              <div className="sf-load-card-head">
                <Line className="sf-load-chip" />
                <Line className="sf-load-chip sf-load-chip--short" />
              </div>
              <Line className="sf-load-card-line" />
              <Line className="sf-load-card-line sf-load-card-line--short" />
              <Line className="sf-load-card-footer" />
            </div>
          ))}
        </div>
      </div>

      <p className="sf-load-status">
        <Loader2 size={15} className="animate-spin" aria-hidden="true" />
        Gathering your courses and topics…
      </p>
    </div>
  )
}

/** Shown while a lesson and its saved session are loading. */
export function LessonLoading({ restoring = false }) {
  return (
    <div className="sf-load-lesson" role="status" aria-live="polite" aria-busy="true">
      <header className="sf-load-lesson-head">
        <Line className="sf-load-back" />
        <Line className="sf-load-lesson-title" />
        <Line className="sf-load-lesson-subtitle" />
      </header>

      <div className="sf-load-lesson-card">
        <div className="sf-load-lesson-icon"><BookOpen size={20} aria-hidden="true" /></div>
        <h2>{restoring ? 'Picking up where you left off' : 'Getting this lesson ready'}</h2>
        <p>{restoring
          ? 'Restoring your answers and the step you were on.'
          : 'Loading the notes and your saved place. This usually takes a moment.'}</p>
        <div className="sf-load-lesson-lines">
          <Line className="sf-load-card-line" />
          <Line className="sf-load-card-line" />
          <Line className="sf-load-card-line sf-load-card-line--short" />
        </div>
        <span className="sf-load-lesson-status">
          <Loader2 size={14} className="animate-spin" aria-hidden="true" />
          {restoring ? 'Restoring your session' : 'Preparing your session'}
        </span>
      </div>
    </div>
  )
}

/** Generic page skeleton for secondary pages (notes, progress, etc.). */
export function PageLoading({ label = 'Loading this page…' }) {
  return (
    <div className="sf-load-page sf-page-load" role="status" aria-live="polite" aria-busy="true">
      <div className="sf-page-load-head">
        <Line className="sf-load-title" />
        <Line className="sf-load-subtitle" />
      </div>
      <div className="sf-load-grid">
        {[0, 1, 2].map((i) => (
          <div className="sf-load-card" key={i}>
            <div className="sf-load-card-head">
              <Line className="sf-load-chip" />
              <Line className="sf-load-chip sf-load-chip--short" />
            </div>
            <Line className="sf-load-card-line" />
            <Line className="sf-load-card-line sf-load-card-line--short" />
            <Line className="sf-load-card-footer" />
          </div>
        ))}
      </div>
      <p className="sf-load-status">
        <Loader2 size={15} className="animate-spin" aria-hidden="true" />
        {label}
      </p>
    </div>
  )
}

export default WorkspaceLoading
