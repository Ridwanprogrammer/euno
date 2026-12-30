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
import { APP_REGISTER_URL } from '../config'

const capabilities = [
  { title: 'Course materials', icon: BookOpen },
  { title: 'Structured notes', icon: FileText },
  { title: 'Guided lessons', icon: Target },
  { title: 'Course glossary', icon: Sparkles },
  { title: 'AI tutor', icon: Brain },
]

const answers = [
  { value: 'yes', label: 'Yes, it is' },
  { value: 'no', label: "No, it's not" },
]

const desktopDownloadUrl =
  'https://github.com/Ridwanprogrammer/euno/releases/latest/download/Euno%20Setup%200.0.0.exe'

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
      <div className="sf-home-page">
        <section className="sf-landing-hero" aria-labelledby="sf-landing-title">
          <div className="sf-landing-wrap sf-landing-hero__inner">
            <div className="sf-landing-hero__stage">
              <div className="sf-landing-hero__copy">
                <p className="sf-home-eyebrow">A study space that moves with you</p>
                <h1 id="sf-landing-title">Study with a clearer<br /><span>next step.</span></h1>
                <p className="sf-landing-lede">
                  Understand a topic, try what you have learned, and get a useful explanation
                  when you need another way through.
                </p>
                <div className="sf-landing-actions" role="group" aria-label="Choose how to use Euno">
                  <a href={APP_REGISTER_URL} className="sf-landing-cta-btn">
                    Open Euno in your browser <span className="sf-cta-icon"><ArrowRight size={16} aria-hidden="true" /></span>
                  </a>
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
              {capabilities.map(({ title, icon: Icon }) => (
                <a key={title} href={APP_REGISTER_URL}>
                  <Icon size={20} strokeWidth={1.6} aria-hidden="true" />
                  <span>{title}</span>
                </a>
              ))}
            </nav>
          </div>
        </section>

        <section className="sf-landing-learning" aria-labelledby="sf-learning-title">
          <div className="sf-landing-wrap sf-landing-learning__grid">
            <div className="sf-landing-learning__copy">
              <p className="sf-home-eyebrow sf-home-eyebrow--section">How learning works</p>
              <h2 id="sf-learning-title">Build understanding one step at a time.</h2>
              <p>
                A good study session is more than reading and recalling. Euno helps you
                connect an explanation to a question, then learn from how you respond.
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
              <p className="sf-home-eyebrow sf-home-eyebrow--section">Everything stays connected</p>
              <h2 id="sf-features-title">Your course, practice, and notes in one place.</h2>
              <p>Move from a tricky topic to the right reference or study tool without losing your place.</p>
            </div>
            <div className="sf-landing-highlights">
              <article className="sf-landing-highlight">
                <Lightbulb size={21} strokeWidth={1.6} aria-hidden="true" />
                <h3>Practise with guidance</h3>
                <p>Work through a concept and see what your answer tells you.</p>
              </article>
              <article className="sf-landing-highlight">
                <FileText size={21} strokeWidth={1.6} aria-hidden="true" />
                <h3>Keep course notes close</h3>
                <p>Return to explanations and diagrams while you work through a lesson.</p>
              </article>
              <article className="sf-landing-highlight">
                <Brain size={21} strokeWidth={1.6} aria-hidden="true" />
                <h3>Ask when you get stuck</h3>
                <p>Explore difficult ideas with an AI tutor that knows your course context.</p>
              </article>
            </div>
            <Link className="sf-landing-text-link" to="/features">See all features</Link>
          </div>
        </section>

        <section className="sf-landing-cta" aria-labelledby="sf-cta-title">
          <div className="sf-landing-wrap sf-landing-cta__inner">
            <img src="/icons/logo-green-mark.png" alt="" className="sf-landing-cta__mark" />
            <div>
              <h2 id="sf-cta-title">Start with the topic in front of you.</h2>
              <p>Open your study space and pick up where you need help.</p>
            </div>
            <a href={APP_REGISTER_URL} className="sf-landing-cta-btn">
              Start learning <span className="sf-cta-icon"><ArrowRight size={16} aria-hidden="true" /></span>
            </a>
          </div>
        </section>
      </div>
    </MarketingShell>
  )
}

export default Landing
