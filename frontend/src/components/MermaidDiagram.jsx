import { useEffect, useId, useState } from 'react'
import { DiagramExpandButton, DiagramLightbox } from './DiagramLightbox'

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

/** Renders a ```mermaid fenced block as an inline SVG. */
export function MermaidDiagram({ code, caption, label = 'Diagram', title }) {
  const rawId = useId()
  const id = `sf-mermaid-${rawId.replace(/[^a-zA-Z0-9-]/g, '')}`
  const [rendered, setRendered] = useState(null)
  const [isFullscreen, setIsFullscreen] = useState(false)
  const renderIsCurrent = rendered?.id === id && rendered?.code === code
  const renderedSvg = renderIsCurrent ? rendered.svg : ''

  useEffect(() => {
    let cancelled = false

    loadMermaid()
      .then((mermaid) => {
        mermaid.initialize({
          startOnLoad: false,
          theme: 'default',
          securityLevel: 'strict',
          themeVariables: { fontFamily: 'system-ui, -apple-system, Segoe UI, sans-serif' },
        })
        return mermaid.render(id, code)
      })
      .then((result) => {
        if (!cancelled) setRendered({ id, code, svg: result.svg, error: '' })
      })
      .catch((err) => {
        if (!cancelled) setRendered({ id, code, svg: '', error: err?.message || 'This diagram could not be drawn.' })
      })

    return () => { cancelled = true }
  }, [code, id])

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
      role="group"
      aria-label={[title, caption].filter(Boolean).join('. ') || label || 'Diagram'}
    >
      {renderedSvg ? (
        <div className="sf-mermaid-surface" dangerouslySetInnerHTML={{ __html: renderedSvg }} />
      ) : (
        <p className="sf-mermaid-loading">Preparing diagram…</p>
      )}
      {renderedSvg && (
        <DiagramExpandButton
          onClick={() => setIsFullscreen(true)}
          label={title || caption || label || 'diagram'}
        />
      )}
      {(title || caption) && (
        <figcaption className="sf-media-caption">
          {title && <strong>{title}</strong>}
          {caption && <span>{caption}</span>}
        </figcaption>
      )}
      <DiagramLightbox
        open={isFullscreen}
        onClose={() => setIsFullscreen(false)}
        title={title}
        caption={caption}
        label={label}
        markup={renderedSvg}
      />
    </figure>
  )
}

export default MermaidDiagram
