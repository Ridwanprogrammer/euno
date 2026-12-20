import { useEffect, useState } from 'react'
import { NavLink, useParams } from 'react-router-dom'
import { useQuery, useQueryClient } from '@tanstack/react-query'
import {
  getTopicByTopicId,
  getGlossaryTerms,
  getLearningSession,
  saveLearningSession,
} from '../lib/eunoData'
import { useAuth } from '../stores/authStore'
import { MarkdownRenderer } from '../components/MarkdownRenderer'
import MermaidDiagram from '../components/MermaidDiagram'
import { TopicPageLink } from '../components/TopicPageLink'
import { ChevronLeft, BookOpen, CheckCircle2, Lightbulb, Loader2, RefreshCw, Target } from 'lucide-react'
import { LessonLoading } from '../components/ui/LoadingState'
import {
  continueAfterFeedback,
  getConsecutiveIncorrectCount,
  getFlowNode,
  getLessonProgress,
  getResponseHistory,
  submitAnswer,
} from '../lib/learningFlow'

function sessionPayload(session) {
  return {
    current_node_id: session.current_node_id,
    responses: session.responses,
    concept_states: session.concept_states,
    misconceptions: session.misconceptions,
    pending_choice_id: session.pending_choice_id,
    is_completed: session.is_completed,
  }
}

export function Learn() {
  const { courseId, topicId } = useParams()
  const { user } = useAuth()
  const queryClient = useQueryClient()
  const [selectedChoice, setSelectedChoice] = useState('')
  const [isSaving, setIsSaving] = useState(false)
  const [saveError, setSaveError] = useState('')
  const [showFoundation, setShowFoundation] = useState(true)
  const sessionKey = ['learning-session', topicId]

  useEffect(() => {
    setShowFoundation(true)
    setSelectedChoice('')
  }, [topicId])

  const {
    data: topic,
    isLoading: isTopicLoading,
    error: topicError,
  } = useQuery({
    queryKey: ['topic', courseId, topicId],
    queryFn: async () => getTopicByTopicId(topicId),
    enabled: Boolean(courseId && topicId),
  })

  const flow = topic?.learning_guide?.sessionFlow

  const {
    data: glossaryTerms = [],
  } = useQuery({
    queryKey: ['glossary-all'],
    queryFn: getGlossaryTerms,
  })
  const {
    data: session,
    isLoading: isSessionLoading,
    error: sessionError,
    refetch: refetchSession,
  } = useQuery({
    queryKey: sessionKey,
    queryFn: async () => {
      const savedSession = await getLearningSession(user.$id, topicId)
      if (savedSession) return savedSession

      return saveLearningSession(user.$id, topicId, {
        current_node_id: flow.startNodeId,
        responses: [],
        concept_states: {},
        misconceptions: [],
        pending_choice_id: '',
        is_completed: false,
      })
    },
    enabled: Boolean(flow) && Boolean(user?.$id),
  })

  const persistSession = async (nextSession) => {
    setIsSaving(true)
    setSaveError('')
    try {
      const saved = await saveLearningSession(user.$id, topicId, sessionPayload(nextSession), session?.id)
      queryClient.setQueryData(sessionKey, saved)
      setSelectedChoice('')
    } catch {
      setSaveError('Your answer could not be saved. Check your connection and try again.')
    } finally {
      setIsSaving(false)
    }
  }

  if (isTopicLoading) return <LessonLoading />

  if (topicError || !topic) {
    return (
      <div className="sf-learn-state sf-learn-state--error" role="alert">
        <h1>Lesson unavailable</h1>
        <p>We could not load this topic. Return to the course and try again.</p>
        <NavLink to={`/courses/${courseId}`} className="sf-learn-back">
          <ChevronLeft size={16} /> Back to course
        </NavLink>
      </div>
    )
  }

  const course = topic.course
  const glossaryContext = {
    originCourse: course?.code || courseId,
    originTopic: topic.title,
    originTopicId: topicId,
  }

  return (
    <div className="sf-learn-page">
      <header className="sf-learn-header">
        <div className="sf-learn-header__top">
          <NavLink to={`/courses/${courseId}`} className="sf-learn-back">
            <ChevronLeft size={16} />
            <span>Back to course</span>
          </NavLink>
          <span className="sf-learn-course">{course?.code || 'Course'}</span>
        </div>
        <h1>{topic.title}</h1>
        <p>A guided session that responds to your answers.</p>
        {flow && (
          <TopicPageLink
            courseId={courseId}
            topicId={topicId}
            page="learn"
            className="sf-learn-secondary-button"
          />
        )}
      </header>

      {!flow ? (
        <section className="sf-learn-state">
          <h2>This guided session is not ready yet</h2>
          <p>For now, use the structured notes for this topic while the guided session is being prepared.</p>
          <NavLink to={`/courses/${courseId}/topics/${topicId}/notes`} className="sf-learn-primary-link">
            <BookOpen size={16} /> Open Notes
          </NavLink>
        </section>
      ) : isSessionLoading ? (
        <LessonLoading restoring />
      ) : sessionError || !session ? (
        <div className="sf-learn-state sf-learn-state--error" role="alert">
          <h2>Your session could not be restored</h2>
          <p>We could not load your saved position. Your existing answers have not been replaced.</p>
          <button type="button" className="sf-learn-secondary-button" onClick={() => refetchSession()}>
            Try again
          </button>
        </div>
      ) : (
        <>
          {showFoundation && flow.foundation && session.responses.length === 0 && !session.is_completed ? (
            <>
              <LessonPath flow={flow} showFoundation />
              <FoundationIntro
                foundation={flow.foundation}
                glossaryTerms={glossaryTerms}
                glossaryContext={glossaryContext}
                onContinue={() => setShowFoundation(false)}
              />
            </>
          ) : (
            <LearningConversation
              key={topicId}
              flow={flow}
              session={session}
              course={course}
              courseId={courseId}
              topic={topic}
              topicId={topicId}
              glossaryTerms={glossaryTerms}
              glossaryContext={glossaryContext}
              isSaving={isSaving}
              selectedChoice={selectedChoice}
              setSelectedChoice={setSelectedChoice}
              saveError={saveError}
              onSubmit={(response) => persistSession(submitAnswer(flow, session, response))}
              onContinue={() => persistSession(continueAfterFeedback(flow, session))}
              onRestart={() => persistSession({
                current_node_id: flow.startNodeId,
                responses: [],
                concept_states: {},
                misconceptions: [],
                pending_choice_id: '',
                is_completed: false,
              })}
            />
          )}
    </>
  )}
</div>
)
}

function BlockLabel({ icon: Icon, children }) {
  return (
    <div className="sf-learn-block-head">
      <span className="sf-learn-block-icon"><Icon size={18} aria-hidden="true" /></span>
      <strong>{children}</strong>
    </div>
  )
}

function LessonProgress({ steps }) {
  const currentIndex = steps.findIndex((step) => step.status === 'current')
  if (currentIndex < 0) return null
  const currentStep = steps[currentIndex]

  return (
    <nav className="sf-learn-progress" aria-label="Lesson progress">
      <span className="sf-learn-progress__label">Lesson path</span>
      <ol>
        <li key={currentStep.node.id} data-progress-state="current">
          <span
            className="sf-learn-progress__step"
            aria-current="step"
            aria-label={`Current step ${currentIndex + 1}: ${currentStep.node.title}`}
            title={currentStep.node.title}
          >
            <span className="sf-learn-progress__index" aria-hidden="true">{currentIndex + 1}</span>
            <span className="sf-learn-progress__title">{currentStep.node.title}</span>
          </span>
        </li>
      </ol>
    </nav>
  )
}

function LearningConversation({
  flow,
  session,
  course,
  courseId,
  topic,
  topicId,
  glossaryTerms,
  glossaryContext,
  isSaving,
  selectedChoice,
  setSelectedChoice,
  saveError,
  onSubmit,
  onContinue,
  onRestart,
}) {
  const [reviewIndex, setReviewIndex] = useState(null)
  const [pendingReviewIndex, setPendingReviewIndex] = useState(null)
  const [pendingAction, setPendingAction] = useState('')
  const [motionDirection, setMotionDirection] = useState('backward')
  const [motionPhase, setMotionPhase] = useState('idle')
  const responseHistory = getResponseHistory(flow, session.responses)
  const progressSteps = getLessonProgress(flow, session)
  const isReviewing = reviewIndex !== null
  const reviewedResponse = isReviewing ? responseHistory[reviewIndex] : null
  const node = reviewedResponse?.node || getFlowNode(flow, session.current_node_id)
  const activeChoice = isReviewing
    ? reviewedResponse.selectedChoice
    : node.question.choices?.find((choice) => choice.id === session.pending_choice_id)
  const activeResponse = isReviewing
    ? reviewedResponse.response
    : session.pending_choice_id
      ? session.responses[session.responses.length - 1]
      : null
  const outcome = isReviewing
    ? reviewedResponse.outcome
    : session.pending_choice_id
      ? node.outcomes[session.pending_choice_id]
      : null

  const isReexplain = node.kind === 'reexplain'
  const choiceExplanations = node.choiceExplanations || {}
  const selectedChoiceId = isReviewing ? activeResponse.choiceId : session.pending_choice_id || null
  const targetNodeId = outcome && !isReviewing
    ? (outcome.conceptStatus === 'needs_review' && outcome.reexplainNodeId
      ? outcome.reexplainNodeId
      : outcome.nextNodeId)
    : null
  const incorrectStreak = getConsecutiveIncorrectCount(flow, session.responses)
  const showSupport = !isReviewing && incorrectStreak >= 3
  const currentResponseIndex = session.is_completed
    ? responseHistory.length - 1
    : session.pending_choice_id
      ? responseHistory.length - 2
      : responseHistory.length - 1
  const previousResponseIndex = isReviewing ? reviewIndex - 1 : currentResponseIndex
  const canReviewPrevious = previousResponseIndex >= 0
  const canNavigate = motionPhase === 'idle' && !isSaving

  const scrollLessonToTop = () => {
    window.scrollTo({
      top: 0,
      behavior: window.matchMedia?.('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth',
    })
  }

  const navigateToResponse = (nextIndex, direction) => {
    if (window.matchMedia?.('(prefers-reduced-motion: reduce)').matches) {
      setReviewIndex(nextIndex)
      scrollLessonToTop()
      return
    }

    scrollLessonToTop()
    setPendingReviewIndex(nextIndex)
    setPendingAction('review')
    setMotionDirection(direction)
    setMotionPhase('exit')
  }

  const navigateWithAction = (action, direction) => {
    if (window.matchMedia?.('(prefers-reduced-motion: reduce)').matches) {
      if (action === 'continue') onContinue()
      if (action === 'restart') onRestart()
      scrollLessonToTop()
      return
    }

    scrollLessonToTop()
    setPendingAction(action)
    setPendingReviewIndex(null)
    setMotionDirection(direction)
    setMotionPhase('exit')
  }

  const handleViewAnimationEnd = async (event) => {
    if (event.target !== event.currentTarget) return

    if (motionPhase === 'exit') {
      if (pendingAction === 'continue') {
        await onContinue()
      } else if (pendingAction === 'restart') {
        await onRestart()
      } else {
        setReviewIndex(pendingReviewIndex)
      }
      setPendingAction('')
      setPendingReviewIndex(null)
      setMotionPhase('enter')
    } else if (motionPhase === 'enter') {
      setMotionPhase('idle')
    }
  }

  const Md = ({ content, className }) => (
    <MarkdownRenderer
      content={content}
      className={className}
      glossaryTerms={glossaryTerms}
      glossaryContext={glossaryContext}
    />
  )

  const handleSubmit = (event) => {
    event.preventDefault()
    if (!selectedChoice || isSaving || isReviewing) return
    onSubmit(node.question.answerType === 'numeric'
      ? { answer: selectedChoice }
      : { choiceId: selectedChoice })
  }

  return (
    <section className="sf-learn-session" aria-label="Guided learning session">
      <LessonProgress steps={progressSteps} />
      <div
        className="sf-learn-thread"
        aria-live="polite"
        data-motion-direction={motionDirection}
        data-motion-phase={motionPhase}
        onAnimationEnd={handleViewAnimationEnd}
      >
        <article className="sf-learn-turn sf-learn-turn--tutor">
          <BlockLabel icon={Lightbulb}>
            {session.is_completed && !isReviewing ? 'What you covered' : isReviewing ? 'Earlier idea' : 'Let’s explore an idea'}
          </BlockLabel>
          <h2>{session.is_completed && !isReviewing ? 'You have finished this session' : node.title}</h2>
          {session.is_completed && !isReviewing ? (
            <p>You worked through the key ideas in this guided session. You can revisit the notes or run through the lesson again.</p>
          ) : (
            <>
              <Md content={node.explanation} className="sf-learn-markdown" />
              {node.sections?.length > 0 && (
                <div className="sf-learn-sections">
                  {node.sections.map((section, index) => (
                    <section
                      className={`sf-learn-section sf-learn-section--${section.kind}`}
                      key={`${section.kind}-${index}`}
                    >
                      <h3>{section.title}</h3>
                      <Md content={section.content} className="sf-learn-markdown" />
                    </section>
                  ))}
                </div>
              )}
              {node.visual && <LearningVisual visual={node.visual} />}
              <div className="sf-learn-example">
                <span>{node.exampleTitle || 'Let’s work through an example'}</span>
                <Md content={node.example} className="sf-learn-markdown" />
              </div>
            </>
          )}
        </article>

        {(!session.is_completed || isReviewing) && (
          <article className="sf-learn-turn sf-learn-turn--tutor sf-learn-question">
            <BlockLabel icon={Target}>{isReviewing ? 'Earlier check' : 'Quick check'}</BlockLabel>
            {isReexplain && <span className="sf-learn-question__tag">Follow-up check</span>}
            <div className="sf-learn-question__prompt" role="heading" aria-level="3">
              <Md content={node.question.prompt} className="sf-learn-markdown" />
            </div>
            {activeResponse && activeChoice && (
              <div className="sf-learn-turn sf-learn-turn--learner">
                <span className="sf-learn-turn__speaker">You</span>
                <Md content={activeChoice.text} className="sf-learn-markdown" />
              </div>
            )}
            {activeResponse && !activeChoice && (
              <div className="sf-learn-turn sf-learn-turn--learner">
                <span className="sf-learn-turn__speaker">You</span>
                <p>{activeResponse.answer}</p>
              </div>
            )}

            {outcome ? (
              <div className={`sf-learn-feedback ${outcome.conceptStatus === 'understood' ? 'is-correct' : 'needs-review'}`}>
                <Md content={outcome.feedback} className="sf-learn-markdown" />
                {outcome.remediation && !isReexplain && (
                  <div className="sf-learn-remediation">
                    <span>Let’s rebuild the idea</span>
                    <Md content={outcome.remediation} className="sf-learn-markdown" />
                  </div>
                )}
                <ChoiceBreakdown
                  node={node}
                  selectedChoiceId={selectedChoiceId}
                  choiceExplanations={choiceExplanations}
                  glossaryTerms={glossaryTerms}
                  glossaryContext={glossaryContext}
                />
                {outcome.conceptStatus === 'needs_review' && !isReexplain && outcome.reexplainNodeId && (
                  <p className="sf-learn-feedback__hint">Not quite — let’s break it down more clearly, then check again.</p>
                )}
              </div>
            ) : (
              <form onSubmit={handleSubmit} className="sf-learn-answer-form">
                <fieldset disabled={isSaving || isReviewing}>
                  {node.question.answerType === 'numeric' ? (
                    <>
                      <legend className="sr-only">Enter a numerical answer</legend>
                      <label className="sf-learn-numeric">
                        <span>Your answer</span>
                        <input
                          type="number"
                          inputMode="decimal"
                          step="any"
                          value={selectedChoice}
                          onChange={(event) => setSelectedChoice(event.target.value)}
                          aria-label="Your numerical answer"
                        />
                      </label>
                    </>
                  ) : (
                    <>
                      <legend className="sr-only">Choose the reasoning that best answers the question</legend>
                      {node.question.choices.map((choice) => (
                        <label className="sf-learn-choice" key={choice.id}>
                          <input
                            type="radio"
                            name={`answer-${node.id}`}
                            value={choice.id}
                            checked={selectedChoice === choice.id}
                            onChange={() => setSelectedChoice(choice.id)}
                          />
                          <span><Md content={choice.text} className="sf-learn-markdown" /></span>
                        </label>
                      ))}
                    </>
                  )}
                </fieldset>
                <button type="submit" className="sf-learn-primary-link" disabled={!selectedChoice || isSaving}>
                  {isSaving ? 'Saving…' : node.question.answerType === 'numeric' ? 'Check my answer' : 'Check my reasoning'}
                </button>
              </form>
            )}
          </article>
        )}

        {saveError && <p className="sf-learn-error" role="alert">{saveError}</p>}

        {showSupport && (
          <SupportPanel
            courseId={courseId}
            course={course}
            topic={topic}
            topicId={topicId}
            conceptId={node.conceptId}
            misconceptionIds={session.misconceptions}
            node={node}
            glossaryTerms={glossaryTerms}
            glossaryContext={glossaryContext}
          />
        )}

        <nav className="sf-learn-navigation" aria-label="Lesson navigation">
          <button
            type="button"
            className="sf-learn-secondary-button"
            onClick={() => navigateToResponse(previousResponseIndex, 'backward')}
            disabled={!canReviewPrevious || !canNavigate}
          >
            <ChevronLeft size={16} /> Previous
          </button>
          {isReviewing ? (
            <button
              type="button"
              className="sf-learn-primary-link"
              onClick={() => navigateToResponse(null, 'forward')}
              disabled={!canNavigate}
            >
              Return to current step
            </button>
          ) : outcome ? (
            <button
              type="button"
              className="sf-learn-primary-link"
              onClick={() => navigateWithAction('continue', 'forward')}
              disabled={isSaving || !canNavigate}
            >
              {isSaving
                ? 'Saving…'
                : targetNodeId === node.id
                  ? 'Try again'
                  : session.is_completed
                    ? 'Review this lesson'
                    : targetNodeId === null
                      ? 'Finish session'
                      : 'Continue'}
            </button>
          ) : null}
        </nav>

        {session.is_completed && (
          <button
            type="button"
            className="sf-learn-secondary-button"
            onClick={() => navigateWithAction('restart', 'forward')}
            disabled={isSaving || !canNavigate}
          >
            <RefreshCw size={15} /> Start again
          </button>
        )}

        {session.is_completed && (
          <p className="sf-learn-complete">
            <CheckCircle2 size={17} /> Session complete
          </p>
        )}
      </div>
    </section>
  )
}

function LearningVisual({ visual }) {
  const isFlow = visual.kind === 'flow'
  const isComparison = visual.kind === 'comparison'

  if (visual.kind === 'mermaid') {
    return (
      <MermaidDiagram
        code={visual.code}
        title={visual.title}
        caption={visual.caption}
        label={visual.title}
      />
    )
  }

  if (visual.kind === 'diagram') {
    return (
      <figure className={`sf-learn-visual sf-learn-visual--${visual.kind}`}>
        <figcaption>{visual.title}</figcaption>
        <img
          className="sf-learn-visual__image"
          src={visual.src}
          alt={visual.alt || visual.title || 'Lesson diagram'}
          loading="lazy"
          decoding="async"
        />
        {visual.caption && <p className="sf-media-caption">{visual.caption}</p>}
      </figure>
    )
  }

  return (
    <figure className={`sf-learn-visual sf-learn-visual--${visual.kind}`}>
      <figcaption>{visual.title}</figcaption>
      {isFlow ? (
        <div className="sf-learn-flow-diagram" role="img" aria-label={`${visual.title}: a three-step flow diagram`}>
          {visual.items.map((item, index) => (
            <div className="sf-learn-flow-diagram__group" key={`${item.label}-${index}`}>
              <div className="sf-learn-flow-diagram__node">
                <span>{item.label}</span>
                <MarkdownRenderer content={item.content} className="sf-learn-markdown" />
              </div>
              {index < visual.items.length - 1 && (
                <span className="sf-learn-flow-diagram__arrow" aria-hidden="true">→</span>
              )}
            </div>
          ))}
        </div>
      ) : (
        <div className={`sf-learn-visual__items${isComparison ? ' sf-learn-visual__items--comparison' : ''}`}>
          {visual.items.map((item, index) => (
            <div className="sf-learn-visual__item" key={`${item.label}-${index}`}>
              <span>{item.label}</span>
              <MarkdownRenderer content={item.content} className="sf-learn-markdown" />
            </div>
          ))}
        </div>
      )}
    </figure>
  )
}

function FoundationIntro({ foundation, glossaryTerms, glossaryContext, onContinue }) {
  const Md = ({ content, className }) => (
    <MarkdownRenderer content={content} className={className} glossaryTerms={glossaryTerms} glossaryContext={glossaryContext} />
  )
  const foundationMedia = foundation.media || {
    src: 'https://images.unsplash.com/photo-1636466497217-26a8cbeaf0aa?fm=jpg&q=82&w=900&auto=format&fit=crop',
    alt: 'A chalkboard covered with mathematical equations',
  }

  return (
    <section className="sf-learn-session sf-learn-foundation" aria-label="Foundational introduction">
      <div className="sf-learn-thread">
        <div className="sf-learn-foundation-grid">
          <article className="sf-learn-turn sf-learn-turn--tutor">
            <BlockLabel icon={Lightbulb}>Let’s explore an idea</BlockLabel>
            <h2>{foundation.title}</h2>
            <Md content={foundation.explanation} className="sf-learn-markdown" />
            {foundation.sections?.length > 0 && (
              <div className="sf-learn-sections">
                {foundation.sections.map((section, index) => (
                  <section className={`sf-learn-section sf-learn-section--${section.kind}`} key={`${section.kind}-${index}`}>
                    <h3>{section.title}</h3>
                    <Md content={section.content} className="sf-learn-markdown" />
                  </section>
                ))}
              </div>
            )}
            {foundation.visual && <LearningVisual visual={foundation.visual} />}
            {foundation.example && (
              <div className="sf-learn-example">
                <span>Let’s work through an example</span>
                <Md content={foundation.example} className="sf-learn-markdown" />
              </div>
            )}
          </article>
          <figure className="sf-learn-foundation-photo">
            <img
              src={foundationMedia.src}
              alt={foundationMedia.alt || 'A visual example for this lesson'}
              loading="lazy"
              decoding="async"
            />
            {foundationMedia.caption && (
              <figcaption className="sf-media-caption">{foundationMedia.caption}</figcaption>
            )}
          </figure>
        </div>
        <p className="sf-learn-feedback__hint">Take your time — nothing to answer here. Continue when you’re ready.</p>
        <button type="button" className="sf-learn-primary-link" onClick={onContinue}>
          Continue
        </button>
      </div>
    </section>
  )
}

function ChoiceBreakdown({ node, selectedChoiceId, choiceExplanations, glossaryTerms, glossaryContext }) {
  const entries = node.question.answerType === 'numeric'
    ? [['correct', null], ['incorrect', null]].map(([id]) => ({ id, text: null }))
    : (node.question.choices || []).map((choice) => ({ id: choice.id, text: choice.text }))

  const reasons = entries
    .map((entry) => ({
      ...entry,
      reason: choiceExplanations[entry.id],
      isSelected: entry.id === selectedChoiceId,
    }))
    .filter((entry) => entry.reason)

  if (reasons.length === 0) return null

  return (
    <div className="sf-learn-choice-breakdown" aria-label="Why each option is right or wrong">
      <span className="sf-learn-choice-breakdown__title">Check every option</span>
      <ul>
        {reasons.map((entry) => (
          <li key={entry.id} className={entry.isSelected ? 'is-selected' : ''}>
            {entry.text && (
              <MarkdownRenderer content={entry.text} className="sf-learn-markdown" glossaryTerms={glossaryTerms} glossaryContext={glossaryContext} />
            )}
            {!entry.text && <strong>{entry.id === 'correct' ? 'Your answer (correct value)' : 'Other answers'}</strong>}
            <MarkdownRenderer content={entry.reason} className="sf-learn-markdown" glossaryTerms={glossaryTerms} glossaryContext={glossaryContext} />
          </li>
        ))}
      </ul>
    </div>
  )
}

function KeywordChips({ keywords = [], glossaryTerms = [], glossaryContext }) {
  if (!keywords || keywords.length === 0) return null
  const known = new Set(glossaryTerms.map((term) => term.slug))
  return (
    <div className="sf-learn-keywords" aria-label="Key terms">
      <span className="sf-learn-keywords__label">Don’t understand a keyword?</span>
      <ul>
        {keywords.map((keyword) => (
          <li key={keyword}>
            {known.has(keyword) ? (
              <MarkdownRenderer
                content={`[[${keyword}]]`}
                className="sf-learn-markdown sf-learn-keyword-term"
                glossaryTerms={glossaryTerms}
                glossaryContext={glossaryContext}
              />
            ) : (
              <span>{keyword}</span>
            )}
          </li>
        ))}
      </ul>
    </div>
  )
}

function SupportPanel({ courseId, course, topic, topicId, conceptId, misconceptionIds = [], node, glossaryTerms, glossaryContext }) {
  const concept = conceptId || node.conceptId
  const keywords = node.keywords || []
  const tutorPrompt = [
    `I'm stuck on a question in ${course?.code || 'MTH201'} — ${topic?.title || 'this topic'}.`,
    `Concept: ${concept}.`,
    misconceptionIds.length > 0 ? `Possible misunderstandings noted: ${misconceptionIds.join(', ')}.` : '',
    `Can you re-teach this idea from scratch with a simple example and check my understanding step by step?`,
  ].filter(Boolean).join(' ')

  const tutorParams = new URLSearchParams({ prompt: tutorPrompt })
  if (course?.code) tutorParams.set('course', course.code)
  if (topicId) tutorParams.set('topic', topicId)
  const tutorUrl = `/chat?${tutorParams.toString()}`

  return (
    <aside className="sf-learn-support" aria-label="Extra help">
      <p className="sf-learn-support__title">Still not quite there? That’s okay.</p>
      <p>You’re not blocked. Try one of these, then keep going.</p>
      <div className="sf-learn-support__actions">
        <NavLink to={tutorUrl} className="sf-learn-secondary-button">
          Study this with AI Tutor
        </NavLink>
      </div>
      {keywords.length > 0 && (
        <KeywordChips keywords={keywords} glossaryTerms={glossaryTerms} glossaryContext={glossaryContext} />
      )}
      {!keywords.length && (
        <NavLink to={`/glossary?originCourse=${encodeURIComponent(courseId || '')}`} className="sf-learn-secondary-button">
          Browse keywords in the glossary
        </NavLink>
      )}
    </aside>
  )
}

function LessonPath({ flow }) {
  const foundation = flow.foundation
  if (!foundation) return null

  return (
    <nav className="sf-learn-progress" aria-label="Lesson path">
      <span className="sf-learn-progress__label">Lesson path</span>
      <ol>
        <li key="__foundation" data-progress-state="current">
          <span className="sf-learn-progress__step" aria-current="step">
            <span className="sf-learn-progress__index" aria-hidden="true">1</span>
            <span className="sf-learn-progress__title">
              {foundation.title || 'Foundation'}
              <span className="sr-only"> (current section)</span>
            </span>
          </span>
        </li>
      </ol>
    </nav>
  )
}

export default Learn
