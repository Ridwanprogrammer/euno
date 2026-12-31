import { useState } from 'react'
import { Link } from 'react-router-dom'
import { ChevronRight, BookOpen, FileText, Sparkles, Bot, UserRound } from 'lucide-react'

const faqs = [
  {
    q: 'How do I start a guided lesson?',
    a: 'Open a course, choose a topic, then select Learn. Guided sessions are available for topics that have them; every topic also has structured notes you can read at your own pace.',
  },
  {
    q: 'Where do I find a definition for a term?',
    a: 'The Glossary collects key terms across your courses. Search by name or use the subject filters to narrow it down.',
  },
  {
    q: 'How are my notes organised?',
    a: 'Notes follow your courses. Open the Notes page to browse them by course, search across titles, and jump back into the full topic.',
  },
  {
    q: 'Can I ask the tutor about any course?',
    a: 'Yes. The AI Tutor works across your enrolled courses and can explain concepts, work through exam questions, or help you revise.',
  },
  {
    q: 'How do I add or remove courses?',
    a: 'Open My Courses and use Add courses to pick from the catalog, including carry-over or cross-department courses. You can also request a missing course there.',
  },
]

const destinations = [
  { label: 'My Courses', to: '/courses', icon: BookOpen },
  { label: 'Notes', to: '/notes', icon: FileText },
  { label: 'Glossary', to: '/glossary', icon: Sparkles },
  { label: 'AI Tutor', to: '/chat', icon: Bot },
  { label: 'Profile', to: '/profile', icon: UserRound },
]

export function HelpPage() {
  const [open, setOpen] = useState(0)

  return (
    <div className="sf-help-page">
      <div className="sf-page-heading">
        <h1>Help &amp; Support</h1>
        <p>Find your way around the workspace.</p>
      </div>

      <div className="sf-help-grid">
        <section className="sf-help-card">
          <h2>Frequently asked</h2>
          {faqs.map((faq, i) => (
            <div className={`sf-faq${open === i ? ' is-open' : ''}`} key={faq.q}>
              <button type="button" onClick={() => setOpen(open === i ? -1 : i)} aria-expanded={open === i}>
                {faq.q}<ChevronRight size={16} aria-hidden="true" />
              </button>
              {open === i && <p>{faq.a}</p>}
            </div>
          ))}
        </section>

        <section className="sf-help-card">
          <h2>Quick links</h2>
          <div className="sf-help-links">
            {destinations.map(({ label, to, icon: Icon }) => (
              <Link key={to} to={to}><Icon size={17} aria-hidden="true" /> {label} <ChevronRight size={15} /></Link>
            ))}
          </div>
        </section>
      </div>
    </div>
  )
}

export default HelpPage
