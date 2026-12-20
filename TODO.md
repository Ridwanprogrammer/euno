# Euno UI Elevation — Implementation Tracker

## Done
- [x] Design tokens (`theme/tokens.css`) with dark/light themes, focus states, reduced motion, overflow clip
- [x] Unified `AppShell` — one Sidebar + TopBar for Dashboard, Courses, Course Detail, Notes, Glossary, Calendar, Progress, Settings, Help
- [x] Sidebar regrouped into Study / Tools / Account, real user identity, no hardcoded institution block
- [x] TopBar with time-based greeting, real semester-event notifications, working theme toggle, working profile menu
- [x] Command palette wired correctly (Ctrl+K)
- [x] `/notes` page migrated: all 42 real topic notes from `Topic.notes`, course folders, search, markdown rendering, prev/next
- [x] New pages: Progress, Settings, Help
- [x] Landing rebuilt: "Learn Smarter. Not Harder.", photographic hero, interactive lesson preview, real feature links, no invented metrics or dead social links
- [x] Landing micro-interactions: one hero entrance, button-in-button icons, answer feedback, hover states — reduced-motion respected
- [x] Hallmark sweep on landing: 0 FAIL (1 waived REFLEX, 1 non-blocking WARN)
- [x] Dashboard rebuilt with real API data: stat tiles, continue-learning, quick access, upcoming dates, course list
- [x] Chat cleaned: single identity, real session titles, no emoji, course-based prompts, thinking state, working stop button, token-aligned styling
- [x] Courses / Calendar / Glossary harmonised with shell tokens; legacy light-workspace overrides fixed
- [x] Removed dead "Forgot password?" and no-op "Remember me" controls
- [x] Mobile verified at 390px for landing, dashboard, chat
- [x] Production build passes; all routes render with zero console errors

## Notes / accepted limitations
- Personal notes (`UserProgress.personal_notes`) remain backend-only because there are currently no progress rows; the shared topic notes are the real content and are fully migrated.
- Guided sessions still exist only for MTH201 topics; other courses correctly direct to structured notes rather than faking a lesson.
- Calendar plots events on their actual dates (Dec 2026–Jan 2027), so November correctly shows 0 events.

## Slop audit follow-up
- [x] Removed duplicate page titles (topbar now shows greeting + context; the page owns the h1)
- [x] Removed duplicate note title inside rendered markdown
- [x] Progress now paginates all 42 topics (was 20) and lost the redundant empty state
- [x] Hid zero-count discipline/bookmark filters on Courses and Glossary
- [x] Removed tracked-caps eyebrows and middle-dot meta strings on Calendar, Glossary, Settings and secondary pages
- [x] Chat empty state is course-aware instead of the generic "What are you studying today?"
- [x] Loading skeleton on Notes instead of a lone line of text in a void
- [x] Hallmark sweep: 0 FAIL across landing + all theme CSS (1 waived REFLEX: blue second line is the reference signature)
- [x] Sidebar is fixed, topbar is the only sticky element; verified layout unchanged at 1440px

## Latest fixes
- [x] Root URL no longer redirects to `/login` when a stale token fails refresh (removed global hard redirect in `lib/api.js`)
- [x] Route changes reset scroll to the top
- [x] Sidebar scrollbar hidden and nav compacted on short viewports
- [x] Light theme is coherent: dark rail/chat stay dark, main workspace flips with proper text contrast (new `theme/light.css`)

## Landing theme adopted app-wide
- [x] Shared dark photo hero band on Dashboard, Notes, Progress, Settings, Help, Courses, Glossary and Calendar
- [x] Landing-scale display type, cyan/citron accents and one reduced-motion-safe entrance on page heroes
- [x] Strong scrim so the baked-in wordmark in the hero asset stays as texture, not a competing logo
- [x] Removed duplicated AI entry points (topbar button + sidebar badge)
- [x] Removed dead CSS classes; fixed stop-button contrast and pure-white tokens
- [x] Hallmark: 0 FAIL across all theme CSS

## Theme consistency + calendar
- [x] Verified every route resolves to the same `rgb(6,16,28)` canvas
- [x] Fixed chat's inline background override that used a different navy
- [x] Topic notes and guided learn pages converted from light canvas to the shared dark theme (`theme/learning.css`)
- [x] Course detail hero now uses the shared photo-band treatment
- [x] Calendar date cells halved from ~140px to 60px height, grid compacted
- [x] Hallmark clean on new learning CSS

## Suggested next
- Wire `UserProgress.personal_notes` into the Notes page once users have progress records.
- Add real personal-note editing (create/save) through the progress API.
- Code-split the large JS bundle (934 kB) with route-level lazy loading.
