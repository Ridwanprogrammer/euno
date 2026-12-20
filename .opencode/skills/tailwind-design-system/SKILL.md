---
name: tailwind-design-system
description: Tailwind CSS v4 configuration with StudyFlow design tokens. Covers brand colors, typography, spacing, shadows, and component styling patterns.
---

# tailwind-design-system

Tailwind CSS v4 configuration with StudyFlow design tokens. This skill covers the exact brand colors, fonts, spacing, shadows, and component styling patterns from the design system.

## When to Use

When working with Tailwind CSS in StudyFlow, especially:
- Adding new utility classes or custom theme values
- Debugging CSS issues (import order, @apply errors)
- Ensuring design token consistency
- Light/dark mode styling

## Design Tokens (from design-system/studyflow/MASTER.md)

### Colors

```css
/* Brand Colors */
--brand-cyan: #06b6d4;
--brand-cyan-hover: #0891b2;
--brand-cyan-light: #22d3ee;
--brand-violet: #8b5cf6;
--brand-violet-hover: #7c3aed;
--brand-emerald: #10b981;
--brand-emerald-hover: #059669;
--brand-amber: #f59e0b;
--brand-rose: #f43f5e;

/* Background */
--bg-primary: #071018;
--bg-secondary: #0b1a2e;
--bg-tertiary: #102238;
--bg-card: #0e1d33;

/* Text */
--text-primary: #e8edf5;
--text-secondary: #9ca8b8;
--text-muted: #6b7c93;

/* Borders */
--border-primary: #1e3a5f;
--border-secondary: #142842;
```

### Typography

```css
/* Fonts */
--font-display: 'Lemon', cursive;    /* Headlines, branding */
--font-body: 'Poppins', sans-serif;   /* Body text, UI */

/* Scale */
--text-xs: 0.75rem;    /* 12px */
--text-sm: 0.875rem;   /* 14px */
--text-base: 1rem;     /* 16px */
--text-lg: 1.125rem;   /* 18px */
--text-xl: 1.25rem;    /* 20px */
--text-2xl: 1.5rem;    /* 24px */
--text-3xl: 1.875rem;  /* 30px */
--text-4xl: 2.25rem;   /* 36px */
--text-5xl: 3rem;      /* 48px */
```

### Spacing

```css
--space-1: 0.25rem;   /* 4px */
--space-2: 0.5rem;    /* 8px */
--space-3: 0.75rem;   /* 12px */
--space-4: 1rem;      /* 16px */
--space-5: 1.25rem;   /* 20px */
--space-6: 1.5rem;    /* 24px */
--space-8: 2rem;      /* 32px */
--space-10: 2.5rem;   /* 40px */
--space-12: 3rem;     /* 48px */
--space-16: 4rem;     /* 64px */
--space-20: 5rem;     /* 80px */
--space-24: 6rem;     /* 96px */
```

### Shadows

```css
--shadow-sm: 0 1px 2px 0 rgb(0 0 0 / 0.05);
--shadow-base: 0 1px 3px 0 rgb(0 0 0 / 0.1), 0 1px 2px -1px rgb(0 0 0 / 0.1);
--shadow-md: 0 4px 6px -1px rgb(0 0 0 / 0.1), 0 2px 4px -2px rgb(0 0 0 / 0.1);
--shadow-lg: 0 10px 15px -3px rgb(0 0 0 / 0.1), 0 4px 6px -4px rgb(0 0 0 / 0.1);
--shadow-xl: 0 20px 25px -5px rgb(0 0 0 / 0.1), 0 8px 10px -6px rgb(0 0 0 / 0.1);
--shadow-glow-cyan: 0 0 20px -5px #06b6d4;
--shadow-glow-violet: 0 0 20px -5px #8b5cf6;
--shadow-glass: 0 8px 32px 0 rgb(0 0 0 / 0.37);
```

### Border Radius

```css
--radius-sm: 0.25rem;   /* 4px */
--radius-base: 0.5rem;  /* 8px */
--radius-md: 0.75rem;   /* 12px */
--radius-lg: 1rem;      /* 16px */
--radius-xl: 1.5rem;    /* 24px */
--radius-2xl: 2rem;     /* 32px */
--radius-full: 9999px;
```

### Transitions

```css
--transition-fast: 150ms ease-out;
--transition-base: 200ms ease-out;
--transition-slow: 300ms ease-out;
```

## Tailwind v4 Configuration (index.css)

```css
@import "tailwindcss";
@reference "tailwindcss";

@tailwind base;
@tailwind components;
@tailwind utilities;

/* Custom utilities */
@utility bg-gradient-brand {
  background: linear-gradient(135deg, var(--brand-cyan) 0%, var(--brand-violet) 100%);
}

@utility glass-panel {
  background: rgba(14, 29, 51, 0.8);
  backdrop-filter: blur(16px);
  border: 1px solid rgba(255, 255, 255, 0.1);
}

@utility glass-panel-light {
  background: rgba(255, 255, 255, 0.8);
  backdrop-filter: blur(16px);
  border: 1px solid rgba(0, 0, 0, 0.1);
}

/* Common component patterns */
@utility course-card {
  @apply relative overflow-hidden transition-all duration-300;
  background: linear-gradient(145deg, #0e1d33 0%, #0b1a2e 100%);
  border: 1px solid var(--border-primary);
}

@utility dashboard-grid {
  @apply grid gap-6;
  grid-template-columns: 1fr;
  @media (min-width: 1024px) {
    grid-template-columns: 2fr 1fr;
  }
}
```

## Common Issues & Fixes

### 1. @import Order Error (Tailwind v4)

**Error**: `@import statements must precede all other statements`

**Fix**: Move `@import "tailwindcss"` BEFORE `@reference "tailwindcss"`

```css
/* WRONG */
@reference "tailwindcss";
@import "tailwindcss";

/* CORRECT */
@import "tailwindcss";
@reference "tailwindcss";
```

### 2. @apply Not Working

**Error**: `@apply` cannot be used with Tailwind v4 in this context

**Fix**: Use plain CSS with design token variables instead:

```css
/* WRONG (Tailwind v3 style) */
.card { @apply bg-slate-900/80 backdrop-blur-xl border border-white/10; }

/* CORRECT (Tailwind v4 with tokens) */
.card {
  background: var(--bg-card);
  backdrop-filter: blur(16px);
  border: 1px solid var(--border-primary);
}
```

### 3. Light/Dark Mode Contrast

**Rule**: Always test both modes. Light mode needs higher opacity for glass cards.

```css
/* Dark mode (default) */
.glass-panel { @apply bg-slate-950/95 backdrop-blur-xl border border-white/10; }

/* Light mode override */
@media (prefers-color-scheme: light) {
  .glass-panel { @apply bg-white/80 backdrop-blur-xl border border-gray-200; }
}
```

## Integration with Component Library

All components in `src/components/ui/` use these tokens:
- Button: brand colors for primary/secondary variants
- Card: glass-panel utility
- Input: border-primary, focus:ring-brand-cyan
- Badge: brand colors for status variants
- Modal: glass-panel with shadow-xl
- Progress: brand-emerald for progress bar