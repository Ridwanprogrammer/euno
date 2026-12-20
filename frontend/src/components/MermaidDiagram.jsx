import { useEffect, useId, useState } from 'react'

let mermaidPromise = null

function loadMermaid() {
  if (typeof window === 'undefined') return Promise.reject(new Error('No window'))
  if (window.mermaid) return Promise.resolve(window.mermaid)
  if (mermaidPromise) return mermaidPromise

  mermaidPromise = new Promise((resolve, reject) => {
    const script = document.createElement('script')
    script.src = '/vendor/mermaid.min.js'
    script.async = true
    script.onload = () => {
      if (window.mermaid) resolve(window.mermaid)
      else reject(new Error('Mermaid did not load'))
    }
    script.onerror = () => {
      script.remove()
      reject(new Error('Mermaid script could not be loaded'))
    }
    document.head.appendChild(script)
  }).catch((error) => {
    mermaidPromise = null
    throw error
  })

  return mermaidPromise
}

function currentTheme() {
  return 'default'
}

/** Renders a ```mermaid fenced block as an inline SVG. */
export function MermaidDiagram({ code, caption, label = 'Diagram', title }) {
  const rawId = useId()
  const id = `sf-mermaid-${rawId.replace(/[^a-zA-Z0-9-]/g, '')}`
  const [rendered, setRendered] = useState(null)
  const [theme, setTheme] = useState(() => currentTheme())
  const renderIsCurrent = rendered?.id === id && rendered?.code === code && rendered?.theme === theme

  useEffect(() => {
    const observer = new MutationObserver(() => setTheme(currentTheme()))
    observer.observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme', 'class'] })
    return () => observer.disconnect()
  }, [])

  useEffect(() => {
    let cancelled = false

    loadMermaid()
      .then((mermaid) => {
        mermaid.initialize({
          startOnLoad: false,
          theme,
          securityLevel: 'strict',
          themeVariables: { fontFamily: 'system-ui, -apple-system, Segoe UI, sans-serif' },
        })
        return mermaid.render(id, code)
      })
      .then((result) => {
        if (!cancelled) setRendered({ id, code, theme, svg: result.svg, error: '' })
      })
      .catch((err) => {
        if (!cancelled) setRendered({ id, code, theme, svg: '', error: err?.message || 'This diagram could not be drawn.' })
      })

    return () => { cancelled = true }
  }, [code, id, theme])

  if (renderIsCurrent && rendered.error) {
    return (
      <figure className="sf-mermaid-figure sf-mermaid-figure--error">
        <pre className="sf-mermaid-code">{code}</pre>
        <figcaption className="sf-media-caption">
          {title && <strong>{title}. </strong>}
          Diagram unavailable: {rendered.error}
        </figcaption>
      </figure>
    )
  }

  return (
    <figure
      className="sf-mermaid-figure"
      role="img"
      aria-label={[title, caption].filter(Boolean).join('. ') || label || 'Diagram'}
    >
      {renderIsCurrent && rendered.svg ? (
        <div className="sf-mermaid-surface" dangerouslySetInnerHTML={{ __html: rendered.svg }} />
      ) : (
        <p className="sf-mermaid-loading">Preparing diagram…</p>
      )}
      {(title || caption) && (
        <figcaption className="sf-media-caption">
          {title && <strong>{title}</strong>}
          {caption && <span>{caption}</span>}
        </figcaption>
      )}
    </figure>
  )
}

export default MermaidDiagram
