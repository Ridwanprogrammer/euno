import React, { forwardRef } from 'react'
import { Loader2 } from 'lucide-react'

const Button = forwardRef(function Button({
  children,
  variant = 'primary',
  size = 'md',
  disabled = false,
  loading = false,
  fullWidth = false,
  leftIcon,
  rightIcon,
  className = '',
  type = 'button',
  ...props
}, ref) {
  const baseStyles = `
    inline-flex items-center justify-center gap-2 font-medium
    transition-colors duration-150 ease-out
    disabled:opacity-50 disabled:cursor-not-allowed cursor-pointer
    select-none
  `

  const variants = {
    primary: `
      bg-blue-600 text-white
      hover:bg-blue-500
    `,
    secondary: `
      bg-slate-900 border border-slate-700 text-slate-100
      hover:bg-slate-800 hover:border-slate-600
    `,
    ghost: `
      text-slate-300 bg-transparent
      hover:text-white hover:bg-white/5
    `,
    ai: `
      bg-blue-600 text-white
      hover:bg-blue-500
    `,
    danger: `
      bg-red-700 text-white
      hover:bg-red-600
    `,
    outline: `
      border border-slate-700 text-slate-200 bg-transparent
      hover:bg-slate-900 hover:border-slate-500 hover:text-white
    `,
  }

  const sizes = {
    sm: 'px-3 py-1.5 text-xs rounded-md',
    md: 'px-4 py-2.5 text-sm rounded-md',
    lg: 'px-5 py-3 text-base rounded-md',
    xl: 'px-6 py-3.5 text-base rounded-md',
    icon: 'p-2.5 rounded-md',
    'icon-sm': 'p-2 rounded-md',
    'icon-lg': 'p-3 rounded-md',
  }

  const width = fullWidth ? 'w-full' : ''

  const iconSize = size === 'sm' || size === 'xs' ? 14 : size === 'lg' ? 20 : 16

  return (
    <button
      ref={ref}
      type={type}
      disabled={disabled || loading}
      className={`${baseStyles} ${variants[variant]} ${sizes[size]} ${width} ${className}`}
      aria-busy={loading}
      aria-disabled={disabled || loading}
      {...props}
    >
      {loading ? (
        <Loader2 size={iconSize} className="animate-spin" aria-hidden="true" />
      ) : (
        <>
          {leftIcon && (
            <span className="flex-shrink-0" aria-hidden="true">
              {React.isValidElement(leftIcon) ? leftIcon : React.createElement(leftIcon, { size: iconSize })}
            </span>
          )}
          {children}
          {rightIcon && (
            <span className="flex-shrink-0" aria-hidden="true">
              {React.isValidElement(rightIcon) ? rightIcon : React.createElement(rightIcon, { size: iconSize })}
            </span>
          )}
        </>
      )}
    </button>
  )
})

Button.displayName = 'Button'

export { Button }