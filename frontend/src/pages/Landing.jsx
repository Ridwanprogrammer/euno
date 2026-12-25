import { useState } from 'react'
import { Link } from 'react-router-dom'
import {
  ArrowRight,
  BookOpen,
  Brain,
  FileText,
  Lightbulb,
  MonitorDown,
  Sparkles,
  Target,
} from 'lucide-react'
import { MarketingShell } from '../components/marketing/MarketingShell'

const capabilities = [
  { title: 'Course materials', icon: BookOpen, to: '/courses' },
  { title: 'Structured notes', icon: FileText, to: '/notes' },
  { title: 'Guided lessons', icon: Target, to: '/courses' },
  { title: 'Course glossary', icon: Sparkles, to: '/glossary' },
  { title: 'AI tutor', icon: Brain, to: '/chat' },
]

const answers = [
  { value: 'yes', label: 'Yes, it is' },
  { value: 'no', label: "No, it's not" },
]

const desktopDownloadUrl =
  'https://github.com/Ridwanprogrammer/euno/releases/latest/download/Euno%20Setup%200.0.0.exe'

function featureRoute(to) {
  return {
    to: '/register',
    state: { from: { pathname: to } },
  }
}

function LessonPreview() {
  const [answer, setAnswer] = useState('')
  return (
    <section id="lesson-preview" className="sf-preview-frame" aria-label="Interactive lesson preview">
      <div className="sf-preview-shell">
        <div className="sf-preview-header">
          <span className="sf-preview-brand"><img src="/icons/logo-green-mark.png" alt="" /> Euno</span>
          <span className="sf-preview-pill">Lesson preview</span>
        </div>
        <div className="sf-preview-context">
          <span className="sf-preview-course">CSC 215</span>
          <h3>Propositional logic</h3>
          <p>Try a short example from a guided lesson.</p>
        </div>
        <div className="sf-preview-body">
          <div className="sf-preview-block sf-preview-block--idea">
            <span className="sf-preview-icon"><Lightbulb size={18} aria-hidden="true" /></span>
            <div>
              <strong>Let&apos;s explore an idea</strong>
              <p>A logical proposition is a statement that can be either true or false. &quot;The sky is blue&quot; is a proposition.</p>
            </div>
          </div>
          <div className="sf-preview-block">
            <span className="sf-preview-icon"><Target size={17} aria-hidden="true" /></span>
            <div>
              <strong>Quick check</strong>
              <p>Is the following a proposition?</p>
              <blockquote>&quot;Read this sentence.&quot;</blockquote>
              <div className="sf-preview-answers">
                {answers.map((option) => (
                  <button
                    key={option.value}
                    type="button"
                    className={answer === option.value ? 'is-selected' : ''}
                    onClick={() => setAnswer(option.value)}
                    aria-pressed={answer === option.value}
                  >
                    {option.label}
                  </button>
                ))}
              </div>
              {answer && (
                <p className="sf-preview-feedback" role="status">
                  {answer === 'no'
                    ? "That's right. A command is not a statement that can be true or false."
                    : 'Not quite. A proposition must be a statement that can be true or false.'}
                </p>
              )}
            </div>
          </div>
        </div>
      </div>
    </section>
  )
}

export function Landing() {
  return (
    <MarketingShell activePage="home">
        <section className="sf-landing-hero" aria-labelledby="sf-landing-title">
          <div className="sf-landing-wrap sf-landing-hero__inner">
            <div className="sf-landing-hero__stage">
              <div className="sf-landing-hero__copy">
                <h1 id="sf-landing-title">Learn Smarter.<br /><span>Not Harder.</span></h1>
                <p className="sf-landing-lede">
                  Euno teaches you, tests your understanding, and helps you study effectively.
                </p>
                <div className="sf-landing-actions" role="group" aria-label="Choose how to use Euno">
                  <Link to="/register" className="sf-landing-cta-btn">
                    Use in your browser <span className="sf-cta-icon"><ArrowRight size={16} aria-hidden="true" /></span>
                  </Link>
                  <a
                    className="sf-landing-desktop-option"
                    href={desktopDownloadUrl}
                    aria-label="Download Euno for Windows"
                  >
                    <MonitorDown size={18} aria-hidden="true" />
                    <span>Download for Windows</span>
                    <span className="sf-desktop-status">Desktop app</span>
                  </a>
                </div>
              </div>
              <LessonPreview />
            </div>

            <nav className="sf-landing-capabilities" aria-label="Euno learning tools">
              {capabilities.map(({ title, icon: Icon, to }) => (
                <Link key={title} {...featureRoute(to)}>
                  <Icon size={20} strokeWidth={1.6} aria-hidden="true" />
                  <span>{title}</span>
                </Link>
              ))}
            </nav>
          </div>
        </section>

        <section className="sf-landing-learning" aria-labelledby="sf-learning-title">
          <div className="sf-landing-wrap sf-landing-learning__grid">
            <div className="sf-landing-learning__copy">
              <h2 id="sf-learning-title">Understand it. Try it. Build on it.</h2>
              <p>
                Get more than questions. Euno introduces a concept, asks follow-up
                questions based on your answers, and fills the gaps step by step.
              </p>
              <ol className="sf-landing-steps">
                <li>
                  <strong>Understand</strong>
                  <span>Start with a clear explanation of the idea.</span>
                </li>
                <li>
                  <strong>Try</strong>
                  <span>Answer a question and see what you know.</span>
                </li>
                <li>
                  <strong>Build</strong>
                  <span>Get a follow-up that meets you where you are.</span>
                </li>
              </ol>
              <Link className="sf-landing-text-link" to="/features">Explore all features</Link>
            </div>
          </div>
        </section>

        <section className="sf-landing-features" aria-labelledby="sf-features-title">
          <div className="sf-landing-wrap">
            <div className="sf-landing-features__intro">
              <h2 id="sf-features-title">One study space for your whole course.</h2>
              <p>Move between guided practice, course notes, and one-to-one support without losing your place.</p>
            </div>
            <div className="sf-landing-highlights">
              <article className="sf-landing-highlight">
                <Lightbulb size={21} strokeWidth={1.6} aria-hidden="true" />
                <h3>Learn through practice</h3>
                <p>Get a clear explanation, then check what you understand.</p>
              </article>
              <article className="sf-landing-highlight">
                <FileText size={21} strokeWidth={1.6} aria-hidden="true" />
                <h3>Keep useful notes close</h3>
                <p>Return to course explanations and diagrams whenever you need them.</p>
              </article>
              <article className="sf-landing-highlight">
                <Brain size={21} strokeWidth={1.6} aria-hidden="true" />
                <h3>Ask for another explanation</h3>
                <p>Work through difficult ideas with the AI tutor and course context.</p>
              </article>
            </div>
            <Link className="sf-landing-text-link" to="/features">See all features</Link>
          </div>
        </section>

        <section className="sf-landing-cta" aria-labelledby="sf-cta-title">
          <div className="sf-landing-wrap sf-landing-cta__inner">
            <img src="/icons/logo-green-mark.png" alt="" className="sf-landing-cta__mark" />
            <div>
              <h2 id="sf-cta-title">Ready to make study time count?</h2>
              <p>Create an account to open your courses, notes, and study tools.</p>
            </div>
            <Link to="/register" className="sf-landing-cta-btn">
              Use in your browser <span className="sf-cta-icon"><ArrowRight size={16} aria-hidden="true" /></span>
            </Link>
          </div>
        </section>
    </MarketingShell>
  )
}

export default Landing
