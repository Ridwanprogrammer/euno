import { Link } from 'react-router-dom'

export function AuthLayout({ title, description, footer, children }) {
  return (
    <main className="auth-page">
      <div className="auth-page__content">
        <Link to="/login" className="auth-brand" aria-label="Euno sign in">
          <img src="/icons/logo-green-mark.png" alt="" />
          <span>Euno</span>
        </Link>
        <p className="auth-tagline">Your personalized learning companion,<br />anytime, anywhere.</p>

        <section className="auth-panel" aria-labelledby="auth-title">
          <header className="auth-heading">
            <h1 id="auth-title">{title}</h1>
            {description && <p>{description}</p>}
          </header>
          {children}
        </section>

        {footer && <div className="auth-footer">{footer}</div>}
      </div>
    </main>
  )
}
