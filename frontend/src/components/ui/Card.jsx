import { forwardRef } from 'react'

const Card = forwardRef(function Card({
  children,
  variant = 'default',
  padding = 'md',
  hover = false,
  className = '',
  as: Component = 'div',
  ...props
}, ref) {
  const variants = {
    default: 'glass-panel',
    strong: 'glass-panel-strong',
    raised: `
      glass-panel-raised
    `,
    course: `
      glass-panel min-h-[240px] flex flex-col gap-3.5
      relative overflow-hidden cursor-pointer
    `,
    topic: `
      glass-panel
      border-l-2 border-transparent
      hover:border-l-cyan-500 hover:bg-white/5
      transition-colors duration-150
    `,
    empty: `
      glass-panel
      border-dashed
      text-center
    `,
    glossary: `
      glass-panel
      transition-colors duration-150
    `,
  }

  const paddings = {
    none: '',
    sm: 'p-4',
    md: 'p-6',
    lg: 'p-8',
    xl: 'p-10',
  }

  const hoverStyles = hover && variant !== 'course' ? `
    hover:border-slate-600
    transition-colors duration-150
  ` : ''

  return (
    <Component
      ref={ref}
      className={`${variants[variant]} ${paddings[padding]} ${hoverStyles} ${className}`}
      {...props}
    >
      {children}
    </Component>
  )
})

Card.displayName = 'Card'

export { Card }