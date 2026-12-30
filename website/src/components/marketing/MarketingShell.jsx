import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { ArrowRight, Menu, X } from 'lucide-react'
import { APP_LOGIN_URL, APP_REGISTER_URL } from '../../config'
import '../../pages/Landing.css'

const CURRENT_YEAR = new Date().getFullYear()

export function MarketingShell({ activePage, children }) {
  const [isMobileMenuOpen, setIsMobileMenuOpen] = useState(false)

  useEffect(() => {
    if (!isMobileMenuOpen) return undefined

    const closeOnEscape = (event) => {
      if (event.key === 'Escape') setIsMobileMenuOpen(false)
    }

    window.addEventListener('keydown', closeOnEscape)
    return () => window.removeEventListener('keydown', closeOnEscape)
  }, [isMobileMenuOpen])

  const homeIsCurrent = activePage === 'home'
  const featuresAreCurrent = activePage === 'features'

  return (
    <div className={`sf-landing${activePage === 'home' ? ' sf-landing--home' : ''}`} id="top">
      <header className="sf-landing-nav">
        <div className="sf-landing-wrap sf-landing-nav__inner">
          <Link to="/" className="sf-landing-brand" aria-label="Euno home">
            <img src="/icons/logo-green-mark.png" alt="" />
            <span>Euno</span>
          </Link>
          <nav
            id="landing-navigation"
            className={`sf-landing-nav__links${isMobileMenuOpen ? ' is-open' : ''}`}
            aria-label="Page navigation"
          >
            <Link
              to="/"
              className={homeIsCurrent ? 'is-current' : undefined}
              aria-current={homeIsCurrent ? 'page' : undefined}
              onClick={() => setIsMobileMenuOpen(false)}
            >
              Home
            </Link>
            <Link
              to="/features"
              className={featuresAreCurrent ? 'is-current' : undefined}
              aria-current={featuresAreCurrent ? 'page' : undefined}
              onClick={() => setIsMobileMenuOpen(false)}
            >
              Features
            </Link>
          </nav>
          <a href={APP_REGISTER_URL} className="sf-landing-cta-btn sf-landing-cta-btn--sm">
            Get started <span className="sf-cta-icon"><ArrowRight size={14} aria-hidden="true" /></span>
          </a>
          <button
            type="button"
            className="sf-landing-menu-toggle"
            aria-label={isMobileMenuOpen ? 'Close navigation' : 'Open navigation'}
            aria-controls="landing-navigation"
            aria-expanded={isMobileMenuOpen}
            onClick={() => setIsMobileMenuOpen((open) => !open)}
          >
            {isMobileMenuOpen ? <X size={20} aria-hidden="true" /> : <Menu size={20} aria-hidden="true" />}
          </button>
        </div>
      </header>

      <main id="main-content">{children}</main>

      <footer className="sf-landing-footer">
        <div className="sf-landing-wrap sf-landing-footer__main">
          <Link to="/" className="sf-landing-brand" aria-label="Euno home">
            <img src="/icons/logo-green-mark.png" alt="" />
            <span>Euno</span>
            <small>Learn. Grow. Achieve.</small>
          </Link>
          <nav aria-label="Footer navigation">
            <Link to="/">Home</Link>
            <Link to="/features">Features</Link>
            <a href={APP_LOGIN_URL}>Sign in</a>
          </nav>
        </div>
        <div className="sf-landing-wrap sf-landing-footer__bottom">
          <span>© {CURRENT_YEAR} Euno</span>
        </div>
      </footer>
    </div>
  )
}
