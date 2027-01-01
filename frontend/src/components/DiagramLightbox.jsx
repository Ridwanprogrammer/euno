import { useEffect, useRef, useState } from 'react'
import { createPortal } from 'react-dom'
import { Maximize2, Minus, Plus, RotateCcw, X } from 'lucide-react'

const MIN_ZOOM = 0.75
const MAX_ZOOM = 3
const ZOOM_STEP = 0.25

function clampZoom(value) {
  return Math.min(MAX_ZOOM, Math.max(MIN_ZOOM, Number(value.toFixed(2))))
}

/** Small pill button that opens a figure in the full-screen diagram viewer. */
export function DiagramExpandButton({ onClick, label = 'diagram', className = '' }) {
  return (
    <button
      type="button"
      className={`sf-diagram-expand${className ? ` ${className}` : ''}`}
      onClick={onClick}
      aria-label={`Open ${label} full screen`}
      title="Open full screen"
    >
      <Maximize2 size={14} aria-hidden="true" />
      <span>Full screen</span>
    </button>
  )
}

/**
 * Full-screen viewer for Mermaid diagrams and lesson diagram images.
 * Pass `markup` for rendered SVG markup, `src`/`alt` for images, or children.
 */
export function DiagramLightbox({
  open,
  onClose,
  title = '',
  caption = '',
  label = 'Diagram',
  src = '',
  alt = '',
  markup = '',
  children,
}) {
  const [zoom, setZoom] = useState(1)
  const closeButtonRef = useRef(null)
  const sheetRef = useRef(null)
  const onCloseRef = useRef(onClose)

  useEffect(() => {
    onCloseRef.current = onClose
  }, [onClose])

  const requestClose = () => {
    setZoom(1)
    onCloseRef.current?.()
  }

  useEffect(() => {
    if (!open) return undefined

    const previouslyFocused = document.activeElement
    const previousOverflow = document.body.style.overflow
    document.body.style.overflow = 'hidden'
    const focusTimer = setTimeout(() => closeButtonRef.current?.focus(), 0)

    const handleKeyDown = (event) => {
      if (event.key === 'Escape') {
        event.preventDefault()
        setZoom(1)
        onCloseRef.current?.()
        return
      }
      if (event.key === '+' || event.key === '=') {
        event.preventDefault()
        setZoom((current) => clampZoom(current + ZOOM_STEP))
        return
      }
      if (event.key === '-') {
        event.preventDefault()
        setZoom((current) => clampZoom(current - ZOOM_STEP))
        return
      }
      if (event.key === '0') {
        event.preventDefault()
        setZoom(1)
        return
      }
      if (event.key === 'Tab' && sheetRef.current) {
        const focusable = sheetRef.current.querySelectorAll('button:not(:disabled)')
        if (!focusable.length) return
        const first = focusable[0]
        const last = focusable[focusable.length - 1]
        if (event.shiftKey && document.activeElement === first) {
          event.preventDefault()
          last.focus()
        } else if (!event.shiftKey && document.activeElement === last) {
          event.preventDefault()
          first.focus()
        }
      }
    }

    document.addEventListener('keydown', handleKeyDown)
    return () => {
      clearTimeout(focusTimer)
      document.removeEventListener('keydown', handleKeyDown)
      document.body.style.overflow = previousOverflow
      if (previouslyFocused instanceof HTMLElement) previouslyFocused.focus()
    }
  }, [open])

  if (!open) return null

  const heading = title || label || 'Diagram'

  return createPortal(
    <div
      className="sf-diagram-lightbox"
      role="dialog"
      aria-modal="true"
      aria-label={`${heading} full screen`}
      onMouseDown={(event) => {
        if (event.target === event.currentTarget) requestClose()
      }}
    >
      <div className="sf-diagram-lightbox__sheet" ref={sheetRef}>
        <header className="sf-diagram-lightbox__bar">
          <div className="sf-diagram-lightbox__heading">
            <p className="sf-diagram-lightbox__kicker">Full screen diagram</p>
            <h2>{heading}</h2>
            {caption && <p className="sf-diagram-lightbox__caption">{caption}</p>}
          </div>
          <div className="sf-diagram-lightbox__controls">
            <div className="sf-diagram-lightbox__zoom" role="group" aria-label="Diagram zoom">
              <button
                type="button"
                onClick={() => setZoom((current) => clampZoom(current - ZOOM_STEP))}
                disabled={zoom <= MIN_ZOOM}
                aria-label="Zoom out"
                title="Zoom out"
              >
                <Minus size={16} aria-hidden="true" />
              </button>
              <span aria-live="polite" aria-label={`Zoom ${Math.round(zoom * 100)} percent`}>
                {Math.round(zoom * 100)}%
              </span>
              <button
                type="button"
                onClick={() => setZoom((current) => clampZoom(current + ZOOM_STEP))}
                disabled={zoom >= MAX_ZOOM}
                aria-label="Zoom in"
                title="Zoom in"
              >
                <Plus size={16} aria-hidden="true" />
              </button>
              <button
                type="button"
                onClick={() => setZoom(1)}
                disabled={zoom === 1}
                aria-label="Reset zoom"
                title="Reset zoom"
              >
                <RotateCcw size={15} aria-hidden="true" />
              </button>
            </div>
            <button
              ref={closeButtonRef}
              type="button"
              className="sf-diagram-lightbox__close"
              onClick={requestClose}
              aria-label="Close full screen"
              title="Close full screen (Esc)"
            >
              <X size={19} aria-hidden="true" />
            </button>
          </div>
        </header>

        <div className="sf-diagram-lightbox__stage">
          <div className="sf-diagram-lightbox__canvas" style={{ width: `${zoom * 100}%` }}>
            {markup && (
              <div
                className="sf-diagram-lightbox__markup"
                dangerouslySetInnerHTML={{ __html: markup }}
              />
            )}
            {src && <img src={src} alt={alt || heading} />}
            {children}
          </div>
        </div>
      </div>
    </div>,
    document.body,
  )
}

export default DiagramLightbox
