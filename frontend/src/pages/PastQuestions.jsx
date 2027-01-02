import { useMemo, useState } from 'react'
import { Link } from 'react-router-dom'
import {
  BookOpen,
  ChevronDown,
  Clock,
  FileQuestion,
  GraduationCap,
  ListChecks,
  Maximize2,
  Search,
  Sparkles,
} from 'lucide-react'
import { MarkdownRenderer } from '../components/MarkdownRenderer'
import { DiagramLightbox } from '../components/DiagramLightbox'
import {
  COS201_PAST_PAPERS,
  COS201_PAST_QUESTION_STATS,
} from '../data/cos201PastQuestions'

function scrollToQuestion(id) {
  if (typeof window === 'undefined') return
  window.setTimeout(() => {
    const node = document.getElementById(`pq-${id}`)
    if (node) node.scrollIntoView({ behavior: 'smooth', block: 'start' })
  }, 60)
}

function QuestionIndex({ paper, expanded, onJump, search, onSearch }) {
  const query = search.trim().toLowerCase()
  const visibleQuestions = paper.questions.filter((question) => {
    if (!query) return true
    const haystack = [
      question.label,
      question.title,
      question.question,
      ...question.topics.map((topic) => topic.label),
    ]
      .join(' ')
      .toLowerCase()
    return haystack.includes(query)
  })

  return (
    <div className="sf-past-qindex">
      <label className="sf-past-qindex__search">
        <Search size={15} aria-hidden="true" />
        <input
          type="search"
          value={search}
          onChange={(event) => onSearch(event.target.value)}
          placeholder="Find a question or topic"
          aria-label="Search questions on this paper"
        />
      </label>

      {visibleQuestions.length === 0 ? (
        <p className="sf-past-qindex__empty">
          No question on this paper matches “{search.trim()}”.
        </p>
      ) : (
        <nav className="sf-past-qindex__nav" aria-label="Questions on this paper">
          {visibleQuestions.map((question) => (
            <button
              key={question.id}
              type="button"
              className={`sf-past-qindex__item${expanded.has(question.id) ? ' is-open' : ''}`}
              onClick={() => onJump(question.id)}
            >
              <span className="sf-past-qindex__number">{question.number}</span>
              <span className="sf-past-qindex__text">
                <strong>{question.title}</strong>
                <span>{question.label}</span>
              </span>
              <ChevronDown size={15} aria-hidden="true" />
            </button>
          ))}
        </nav>
      )}
    </div>
  )
}

function SourcePages({ paper, onPreview, compact = false }) {
  return (
    <div className={`sf-past-source${compact ? ' sf-past-source--compact' : ''}`}>
      <div className="sf-past-source__head">
        <span className="sf-past-source__eyebrow">Original paper</span>
        <span className="sf-past-source__hint">Tap a page to zoom</span>
      </div>
      <div className="sf-past-source__grid">
        {paper.pages.map((page, index) => (
          <button
            key={page.src}
            type="button"
            className="sf-past-source__thumb"
            onClick={() => onPreview(page)}
            aria-label={`Open ${page.label} in full screen`}
          >
            <span className="sf-past-source__image">
              <img src={page.src} alt="" loading="lazy" decoding="async" />
              <span className="sf-past-source__zoom" aria-hidden="true">
                <Maximize2 size={13} />
              </span>
            </span>
            <span className="sf-past-source__label">
              <span>Page {index + 1}</span>
              <span>{page.short || page.caption || `Page ${index + 1}`}</span>
            </span>
          </button>
        ))}
      </div>
    </div>
  )
}

export function PastQuestions() {
  const [paperId, setPaperId] = useState(COS201_PAST_PAPERS[0].id)
  const [expanded, setExpanded] = useState(
    () => new Set([COS201_PAST_PAPERS[0].questions[0].id]),
  )
  const [search, setSearch] = useState('')
  const [previewPage, setPreviewPage] = useState(null)

  const paper = useMemo(
    () => COS201_PAST_PAPERS.find((item) => item.id === paperId) || COS201_PAST_PAPERS[0],
    [paperId],
  )

  const allOpen = paper.questions.every((question) => expanded.has(question.id))

  const selectPaper = (nextId) => {
    if (nextId === paperId) return
    const nextPaper = COS201_PAST_PAPERS.find((item) => item.id === nextId)
    setPaperId(nextId)
    setSearch('')
    setExpanded(new Set(nextPaper ? [nextPaper.questions[0].id] : []))
  }

  const toggleQuestion = (id) => {
    setExpanded((current) => {
      const next = new Set(current)
      if (next.has(id)) next.delete(id)
      else next.add(id)
      return next
    })
  }

  const toggleAll = () => {
    setExpanded(
      allOpen ? new Set() : new Set(paper.questions.map((question) => question.id)),
    )
  }

  const jumpToQuestion = (id) => {
    setExpanded((current) => new Set(current).add(id))
    scrollToQuestion(id)
  }

  return (
    <div className="sf-past-page">
      <header className="sf-past-hero">
        <div className="sf-past-hero__copy">
          <p className="sf-past-hero__eyebrow">
            <span>Federal University Gusau</span>
            <span aria-hidden="true">·</span>
            <span>COS 201</span>
          </p>
          <h1>Past Questions</h1>
          <p className="sf-past-hero__lede">
            COS 201 Computer Programming I papers, transcribed from the original
            question sheets and answered in full — so you can attempt each question,
            then check your work against a complete worked solution.
          </p>
          <div className="sf-past-hero__stats" aria-label="Past question stats">
            <span>
              <FileQuestion size={15} aria-hidden="true" />
              {COS201_PAST_QUESTION_STATS.papers} papers
            </span>
            <span>
              <ListChecks size={15} aria-hidden="true" />
              {COS201_PAST_QUESTION_STATS.questions} questions
            </span>
            <span>
              <Sparkles size={15} aria-hidden="true" />
              Detailed worked answers
            </span>
          </div>
        </div>

        <aside className="sf-past-hero__note">
          <span className="sf-past-hero__note-icon" aria-hidden="true">
            <GraduationCap size={20} />
          </span>
          <div>
            <strong>Only COS 201</strong>
            <p>Computer Programming I · 2025/2026 exam and 2026/2027 assignment</p>
          </div>
        </aside>
      </header>

      <div className="sf-past-papers" role="tablist" aria-label="COS 201 past papers">
        {COS201_PAST_PAPERS.map((item) => (
          <button
            key={item.id}
            type="button"
            role="tab"
            aria-selected={item.id === paper.id}
            className={`sf-past-paper-tab${item.id === paper.id ? ' is-active' : ''}`}
            onClick={() => selectPaper(item.id)}
          >
            <span className="sf-past-paper-tab__kind">{item.kind}</span>
            <strong>{item.session}</strong>
            <span className="sf-past-paper-tab__meta">
              {item.questions.length} {item.questions.length === 1 ? 'question' : 'questions'}
            </span>
          </button>
        ))}
      </div>

      <div className="sf-past-layout">
        <aside className="sf-past-rail" aria-label="Paper navigation">
          <div className="sf-past-rail__card">
            <div className="sf-past-rail__head">
              <div>
                <span className="sf-past-rail__eyebrow">On this paper</span>
                <strong>{paper.session}</strong>
              </div>
              <span className="sf-past-rail__count">{paper.questions.length}</span>
            </div>
            <QuestionIndex
              paper={paper}
              expanded={expanded}
              onJump={jumpToQuestion}
              search={search}
              onSearch={setSearch}
            />
          </div>

          <div className="sf-past-rail__card sf-past-rail__source-card">
            <SourcePages paper={paper} onPreview={setPreviewPage} />
          </div>

          <Link to={`/courses/${encodeURIComponent('COS201')}`} className="sf-past-rail__link">
            <BookOpen size={16} aria-hidden="true" />
            <span>
              <strong>Revise the course</strong>
              <span>Open COS 201 notes &amp; lessons</span>
            </span>
          </Link>
        </aside>

        <div className="sf-past-main">
          <section className="sf-past-paper-head">
            <div className="sf-past-paper-head__top">
              <div>
                <p className="sf-past-paper-head__kicker">
                  {paper.institution}
                </p>
                <h2>
                  {paper.title}
                  <span className="sf-past-paper-head__code">{paper.courseCode}</span>
                </h2>
                <p className="sf-past-paper-head__summary">{paper.summary}</p>
              </div>
              <div className="sf-past-paper-head__pages">
                {paper.pages.map((page, index) => (
                  <button
                    key={page.src}
                    type="button"
                    className="sf-past-ghost-btn"
                    onClick={() => setPreviewPage(page)}
                  >
                    <Maximize2 size={14} aria-hidden="true" />
                    Paper · Page {index + 1}
                  </button>
                ))}
              </div>
            </div>
            <div className="sf-past-paper-head__meta">
              {paper.duration && (
                <span>
                  <Clock size={14} aria-hidden="true" />
                  {paper.duration}
                </span>
              )}
              {paper.units && <span>{paper.units} units</span>}
              <span>{paper.instructions}</span>
            </div>
          </section>

          <div className="sf-past-mobile-index">
            <QuestionIndex
              paper={paper}
              expanded={expanded}
              onJump={jumpToQuestion}
              search={search}
              onSearch={setSearch}
            />
          </div>

          <div className="sf-past-toolbar">
            <div>
              <span className="sf-past-toolbar__eyebrow">Worked solutions</span>
              <p>
                Try each question first, then reveal the detailed answer.
              </p>
            </div>
            <button type="button" className="sf-past-ghost-btn" onClick={toggleAll}>
              {allOpen ? 'Collapse all answers' : 'Expand all answers'}
            </button>
          </div>

          <div className="sf-past-questions">
            {paper.questions.map((question) => {
              const isOpen = expanded.has(question.id)
              const answerId = `pq-answer-${question.id}`
              const askPrompt = `Help me revise this COS 201 past question: ${question.label} — ${question.title}. Explain the answer step by step and give me a similar practice question.`
              return (
                <article
                  key={question.id}
                  id={`pq-${question.id}`}
                  className={`sf-past-q${isOpen ? ' is-open' : ''}`}
                >
                  <header className="sf-past-q__head">
                    <div className="sf-past-q__number" aria-hidden="true">
                      {question.number}
                    </div>
                    <div className="sf-past-q__heading">
                      <p className="sf-past-q__label">{question.label}</p>
                      <h3>{question.title}</h3>
                      <div className="sf-past-q__topics">
                        {question.topics.map((topic) => (
                          <Link
                            key={topic.id}
                            to={`/courses/COS201/topics/${topic.id}/notes`}
                            className="sf-past-topic-chip"
                          >
                            {topic.label}
                          </Link>
                        ))}
                      </div>
                    </div>
                    <button
                      type="button"
                      className="sf-past-q__toggle"
                      aria-expanded={isOpen}
                      aria-controls={answerId}
                      onClick={() => toggleQuestion(question.id)}
                    >
                      <span>{isOpen ? 'Hide answer' : 'Show answer'}</span>
                      <ChevronDown size={16} aria-hidden="true" />
                    </button>
                  </header>

                  <div className="sf-past-q__prompt">
                    <span className="sf-past-q__prompt-label">Question</span>
                    <MarkdownRenderer
                      content={question.question}
                      className="sf-markdown-body sf-past-question-md"
                    />
                  </div>

                  {isOpen && (
                    <div id={answerId} className="sf-past-answer">
                      <div className="sf-past-answer__label">
                        <Sparkles size={14} aria-hidden="true" />
                        Detailed answer
                      </div>
                      <MarkdownRenderer
                        content={question.answer}
                        className="sf-markdown-body sf-past-answer-md"
                      />
                      <div className="sf-past-answer__footer">
                        <span>Reviewed for the COS 201 syllabus</span>
                        <Link
                          to={`/chat?prompt=${encodeURIComponent(askPrompt)}`}
                          className="sf-past-ai-link"
                        >
                          <Sparkles size={14} aria-hidden="true" />
                          Ask AI about this question
                        </Link>
                      </div>
                    </div>
                  )}
                </article>
              )
            })}
          </div>

          <footer className="sf-past-footer">
            <div>
              <span className="sf-past-footer__eyebrow">Keep going</span>
              <h3>Finished this paper?</h3>
              <p>
                Go back to the notes for a topic you found tricky, or ask the AI
                tutor to generate fresh practice questions.
              </p>
            </div>
            <div className="sf-past-footer__actions">
              <Link to="/courses/COS201" className="sf-past-btn sf-past-btn--primary">
                <BookOpen size={16} aria-hidden="true" />
                Open COS 201
              </Link>
              <Link
                to={`/chat?prompt=${encodeURIComponent('Give me a timed COS 201 practice quiz on classes, loops, methods and encapsulation.')}`}
                className="sf-past-btn"
              >
                <Sparkles size={16} aria-hidden="true" />
                Practice with AI
              </Link>
            </div>
          </footer>
        </div>
      </div>

      <DiagramLightbox
        open={Boolean(previewPage)}
        onClose={() => setPreviewPage(null)}
        title={previewPage?.label || 'Original paper'}
        caption={previewPage?.caption || ''}
        label="Question paper"
        src={previewPage?.src || ''}
        alt={previewPage?.label || 'COS 201 question paper'}
      />
    </div>
  )
}

export default PastQuestions
