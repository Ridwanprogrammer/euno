import {
  ArrowRight,
  BookOpen,
  Brain,
  CalendarDays,
  CheckCircle2,
  FileText,
  Lightbulb,
  Sparkles,
} from 'lucide-react'
import { MarketingShell } from '../components/marketing/MarketingShell'
import { APP_REGISTER_URL } from '../config'
import './Features.css'

const studyTools = [
  {
    title: 'Course library',
    description: 'Keep subjects, topics, and learning materials together in one place.',
    icon: BookOpen,
  },
  {
    title: 'Structured notes',
    description: 'Read clear explanations, worked examples, and diagrams at your own pace.',
    icon: FileText,
  },
  {
    title: 'AI tutor',
    description: 'Ask follow-up questions and work through difficult problems step by step.',
    icon: Brain,
  },
  {
    title: 'Course glossary',
    description: 'Look up key terms in context while reading notes or practising.',
    icon: Sparkles,
  },
  {
    title: 'Study calendar',
    description: 'Keep important dates visible alongside your regular study work.',
    icon: CalendarDays,
  },
  {
    title: 'Learning progress',
    description: 'See what you have covered and where you may want another pass.',
    icon: CheckCircle2,
  },
]

export function FeaturesPage() {
  return (
    <MarketingShell activePage="features">
      <section className="sf-landing-hero sf-features-hero" aria-labelledby="sf-features-title">
        <div className="sf-landing-wrap sf-landing-hero__inner">
          <div className="sf-features-hero__stage">
            <div className="sf-landing-hero__copy">
              <p className="sf-features-eyebrow">A connected study space</p>
              <h1 id="sf-features-title">Understand the idea.<br /><span>Own the answer.</span></h1>
              <p className="sf-landing-lede">
                Euno brings guided lessons, course notes, an AI tutor, and study planning together
                so you can keep moving when a topic gets difficult.
              </p>
              <div className="sf-landing-actions">
                <a href={APP_REGISTER_URL} className="sf-landing-cta-btn">
                  Start learning <span className="sf-cta-icon"><ArrowRight size={16} aria-hidden="true" /></span>
                </a>
                <a href="#study-tools" className="sf-landing-demo-link">
                  <span className="sf-demo-icon"><ArrowRight size={14} aria-hidden="true" /></span>
                  Explore the tools
                </a>
              </div>
            </div>

            <div className="sf-features-preview" aria-label="Sample guided lesson">
              <div className="sf-features-preview__header">
                <span className="sf-preview-brand"><img src="/icons/logo-green-mark.png" alt="" /> Euno</span>
                <span className="sf-preview-pill">Guided lesson</span>
              </div>
              <div className="sf-features-preview__context">
                <span className="sf-preview-course">CSC 215</span>
                <h2>Propositional logic</h2>
                <p>Build the concept, then test your reasoning.</p>
              </div>
              <div className="sf-features-preview__body">
                <div className="sf-features-preview__card sf-features-preview__card--idea">
                  <span className="sf-preview-icon"><Lightbulb size={18} aria-hidden="true" /></span>
                  <div>
                    <strong>Start with the idea</strong>
                    <p>A proposition is a statement that can be true or false.</p>
                  </div>
                </div>
                <div className="sf-features-preview__card">
                  <span className="sf-preview-icon"><CheckCircle2 size={17} aria-hidden="true" /></span>
                  <div className="sf-features-preview__question">
                    <strong>Try a quick check</strong>
                    <p>Is “Read this sentence” a proposition?</p>
                    <div className="sf-features-preview__answers" aria-label="Sample answers">
                      <span>Yes, it is</span>
                      <span className="is-selected">No, it&apos;s not</span>
                    </div>
                    <p className="sf-features-preview__feedback">
                      A command cannot be true or false, so it is not a proposition.
                    </p>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      <section className="sf-features-guided" aria-labelledby="sf-guided-title">
        <div className="sf-landing-wrap">
          <div className="sf-features-section-heading">
            <div>
              <p className="sf-features-eyebrow sf-features-eyebrow--light">Guided lessons</p>
              <h2 id="sf-guided-title">Practice that responds to what you understand.</h2>
            </div>
            <p>
              Work through a topic in small steps. Your answer shapes the next explanation,
              and your place is saved as you go.
            </p>
          </div>
          <div className="sf-features-guided__panel">
            <div className="sf-features-guided__copy">
              <h3>Less guessing. More useful feedback.</h3>
              <p>
                Each lesson combines a focused explanation with a question that checks your
                reasoning. If something is unclear, Euno can break the idea down and give you
                another chance to apply it.
              </p>
              <ul>
                <li><CheckCircle2 size={17} aria-hidden="true" /> Revisit earlier answers</li>
                <li><CheckCircle2 size={17} aria-hidden="true" /> See why each option is right or wrong</li>
                <li><CheckCircle2 size={17} aria-hidden="true" /> Resume from your saved place</li>
              </ul>
            </div>
            <ol className="sf-features-guided__steps">
              <li>
                <span>01</span>
                <div><strong>Understand</strong><p>Read the key idea in plain language.</p></div>
              </li>
              <li>
                <span>02</span>
                <div><strong>Try</strong><p>Answer a question about the concept.</p></div>
              </li>
              <li>
                <span>03</span>
                <div><strong>Build</strong><p>Get the next step that fits your response.</p></div>
              </li>
            </ol>
          </div>
        </div>
      </section>

      <section className="sf-features-tools" id="study-tools" aria-labelledby="sf-tools-title">
        <div className="sf-landing-wrap">
          <div className="sf-features-section-heading sf-features-section-heading--tools">
            <div>
              <p className="sf-features-eyebrow sf-features-eyebrow--light">Around every lesson</p>
              <h2 id="sf-tools-title">The rest of your study space, ready when you need it.</h2>
            </div>
            <p>Move between learning, reference, support, and planning without losing the thread.</p>
          </div>
          <div className="sf-features-tools__grid">
            {studyTools.map(({ title, description, icon: Icon }) => (
              <article className="sf-features-tool" key={title}>
                <span className="sf-features-tool__icon"><Icon size={20} strokeWidth={1.7} aria-hidden="true" /></span>
                <div>
                  <h3>{title}</h3>
                  <p>{description}</p>
                </div>
              </article>
            ))}
          </div>
        </div>
      </section>

      <section className="sf-landing-cta" aria-labelledby="sf-features-cta-title">
        <div className="sf-landing-wrap sf-landing-cta__inner">
          <img src="/icons/logo-green-mark.png" alt="" className="sf-landing-cta__mark" />
          <div>
            <h2 id="sf-features-cta-title">Start with the topic in front of you.</h2>
            <p>Bring your courses, notes, and practice into one study space.</p>
          </div>
          <a href={APP_REGISTER_URL} className="sf-landing-cta-btn">
            Get started <span className="sf-cta-icon"><ArrowRight size={16} aria-hidden="true" /></span>
          </a>
        </div>
      </section>
    </MarketingShell>
  )
}

export default FeaturesPage
