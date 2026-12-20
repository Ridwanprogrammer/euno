---
name: react-components
description: Reusable component library best practices for StudyFlow React frontend. Guidelines for Button, Card, Input, Badge, Modal, Avatar, Progress, Tooltip, and layout components.
---

# react-components

Reusable component library best practices for the StudyFlow React frontend. This skill covers the component library built during the migration from vanilla JS to React + Django.

## When to Use

When building or reviewing React components for StudyFlow, especially:
- New UI components to add to the component library
- Reviewing existing components for consistency
- Fixing prop-type warnings or rendering issues
- Ensuring design system consistency

## Component Library Standards

### Required Components (already implemented)

| Component | Status | Key Rules |
|-----------|--------|-----------|
| **Button** | Built | - Use `asChild` pattern when possible<br>- Always provide meaningful `aria-label`<br>- Include loading state support<br>- Consistent hover transitions (150-300ms) |
| **Card** | Built | - Glassmorphism style with backdrop-blur<br>- Consistent padding and max-width<br>- Light/dark mode contrast<br>- No emoji icons (use SVG) |
| **Input** | Built | - Always pair with `<label>`<br>- Include `is-error` state styling<br>- Proper `autoComplete` attributes<br>- Consistent sizing with design tokens |
| **Badge** | Built | - Color-coded by status (primary, success, warning, error)<br>- Small variant for inline use<br>- Accessible color contrast |
| **Modal** | Built | - Focus trap management<br>- Escape key to close<br>- Backdrop click to close (configurable)<br>- Accessible aria-labelledby/aria-describedby |
| **Avatar** | Built | - Fall initials when no image<br>- Size variants (sm, md, lg)<br>- Fallback color based on first letter<br>- Accessible alt text |
| **Progress** | Built | - Accessible aria-valuenow/aria-valuemin/aria-valuemax<br>- Color-coded by progress level<br>- Text label for percentage<br>- Responsive width |
| **Tooltip** | Built | - Delayed appearance (150ms)<br>- Follows cursor or anchors to element<br>- Disappears on hover out<br>- Accessible with proper title attribute |
| **Sidebar** | Built | - Fixed positioning with smooth transitions<br>- Responsive collapse/expand<br>- Arrow key navigation support<br>- Accessible aria-label |
| **TopBar** | Built | - Fixed header with brand styling<br>- Logout/CTA buttons<br>- Light/dark mode support<br>- Consistent spacing |

### Key Prop Warning Fixes

**Common issue**: Using array index `key={i}` instead of unique identifiers.

**Fix pattern**: Always use unique IDs from data:

```jsx
// WRONG
{courses.map((course, i) => <CourseCard key={i} course={course} />)

// CORRECT  
{courses.map((course) => <CourseCard key={course.id} course={course} />}
```

**Files fixed during migration**:
- `Chat.jsx` - `quickPrompts` now uses `item.id`, messages use `msg-${i}-${msg.role}`
- `Glossary.jsx` - `worked_examples` uses `example-${i}`
- `Courses.jsx` - skeletons use `skeleton-${i}`
- `CourseDetail.jsx` - skeletons use `skeleton-topic-${i}`
- `Topic.jsx` - outline uses `anchor` (unique slug)

## Design System Integration

- All components use tokens from `design-system/studyflow/MASTER.md`
- Tailwind config maps exact brand colors, fonts, spacing, shadows
- Light/dark mode support built into each component
- Glassmorphism style consistent across Card, dashboard panels

## Integration with Django API

- Components fetch from `http://localhost:8000/api/`
- Authentication uses JWT with email as USERNAME_FIELD
- Error handling consistent across all API calls
- Query keys follow `['resource']` pattern for React Query caching

## Recent Fixes (Oct 2026)

1. **Auth login**: Fixed to send `email` field instead of `username` (backend uses email as USERNAME_FIELD)
2. **Key prop warnings**: Resolved across 5 page components (Chat, Glossary, Courses, CourseDetail, Topic)
3. **CSS import order**: Fixed `@import` before `@tailwind` directives
4. **Blank page issue**: Removed conflicting `main.scss` import from `main.jsx`