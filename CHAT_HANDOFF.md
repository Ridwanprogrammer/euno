# Euno project handoff

This is a reusable starting point for a new Copilot/OpenCode chat opened from `C:\Users\RIDWAN\Documents\Study`. The active app is nested under `React-studyflow\`; the sibling `studyflow\` is the older vanilla implementation.

## Copy/paste starting prompt

> We are working on Euno. The active application is `C:\Users\RIDWAN\Documents\Study\React-studyflow\`. The sibling `C:\Users\RIDWAN\Documents\Study\studyflow\` folder is the older vanilla version: inspect it only when comparing earlier behavior, content, or branding. Do not treat it as the active implementation target.
>
> Euno is an MVP for university students that teaches stable, academically correct course material in ways that adapt to each learner. Learn is the primary experience; Notes is its supporting reference. A good learning flow explains an idea, asks a focused question, explains why an answer is right or wrong, teaches/reinforces the next idea, and asks again. Correct answers still need reasoning. Personalize the delivery based on feedback or observed needs, never the underlying facts. Preference questions should be brief and occasional; AI tutoring should remain optional.
>
> Other agents/OpenCode may make changes. First inspect Git status, recent commits, and relevant diffs. Preserve existing and in-progress work: do not reset, revert, overwrite, or silently fix another agent's edits. My preferred collaboration is for agents to implement and for you to review their work against product scope, correctness, and UI/UX, then report evidence-based, severity-ranked findings. Do not edit code unless I ask you to fix findings or otherwise direct implementation. Clearly state what was and was not verified. Prefer the in-app browser for visual checks when available. Do not use production accounts or expose credentials.

## Project folders and context

- **Active React app:** `React-studyflow\`
  - Frontend: `React-studyflow\frontend\` (React/Vite)
  - Backend: `React-studyflow\backend\` (Django REST API)
  - Design references: `React-studyflow\UI\`
  - Local/deployed API setup: `React-studyflow\DEPLOYMENT_GUIDE.md`
- **Older version:** `studyflow\` (vanilla). Use it only as a comparison source; edit it only if explicitly asked.
- The chat may open from the parent `Study` directory. Always use the correct nested path and check Git state first.
- UI references are inspiration for palette and visual language, not templates. Do not copy their layout/content wholesale or invent metrics.

## Product and collaboration expectations

1. Learn first; Notes second. Learn is for understanding and feedback; Notes is the stable structured reference.
2. Personalize teaching, not truth. Facts, definitions, and academic correctness remain stable.
3. Feedback should explain reasoning for correct and incorrect answers. Use wrong answers to identify possible misunderstandings, not just show red/green feedback.
4. Keep scope MVP-sized: prioritize learning outcomes, useful feedback, correctness, accessibility, and clarity over speculative features or gamification.
5. Review before changing. Inspect current source/diffs, validate behavior and visuals, report findings and uncertainty, then wait for the user's direction. A review request alone does not authorize fixes.
6. Distinguish source review, tests/build, saved screenshot review, and a fresh authenticated live-browser check. Do not claim a visual check unless it happened.

## Timeline of this chat/project

The conversation was long and portions were summarized. This is a high-level timeline of confirmed milestones, not a complete log of every turn.

| Stage | Milestones |
|---|---|
| Project transition | Development moved from the older `studyflow\` implementation to `React-studyflow\`. Work included React login/register/logout, theme alignment, and authenticated-page UX. |
| Local development and UI review | The user requested deployment/local-backend documentation, comparison with UI images, authenticated-page improvements, and a focused Chat UX review. `DEPLOYMENT_GUIDE.md` explains local Django/Vite routing and deployed Render/Netlify routing. |
| Whole-app redesign | The user requested a whole-app redesign based on `React-studyflow\UI\`, clarifying that only the theme/colors/design language should be adapted. Work added/refined a shared shell, tokens, landing page, dashboard, courses, Notes, Progress, Settings, Help, Chat, Glossary, and Calendar styling. |
| Nov 25–28, 2026 | Local commits harmonized themes across routes and polished app-shell/page UI; the latest known redesign commit was `d7b5b9a` (theme consistency and compact calendar cells). A previous status showed local `main` nine commits ahead of `origin/main`. Recheck before relying on this. |
| Dec 1, 2026: product audit | A read-only audit reviewed routes, Learn/Notes, authored content, tests, and existing screenshots. Frontend lint/build and prior Django checks passed then, but the live authenticated visual audit was incomplete. |
| Dec 1, 2026: ranked findings | Reported issues: dashboard continuation was not Learn-first; calendar trailing row remained too tall; same-day events could disappear from Upcoming; Notes copy/error fallback could mislead. The older screenshot review was not a fresh full-route browser check. No code was changed in that review. |
| Dec 2, 2026: new agent work found | A fresh status check found uncommitted changes across learning-flow JSON/logic/tests, Learn, Chat, and learning/theme CSS, plus an untracked `OPENCODE_WORKFLOW.md`. Those changes have not yet been reviewed or validated in this handoff. Preserve them and inspect first. |

## Current worktree snapshot (recheck on startup)

At the last check, branch `main` was nine commits ahead of `origin/main`; two agent-host commits appeared above the known `d7b5b9a` redesign commit. The following changes were uncommitted at that time:

- `React-studyflow/backend/_content/mth201_learning_flows.json`
- `React-studyflow/backend/courses/learning.py`
- `React-studyflow/backend/courses/tests.py`
- `React-studyflow/frontend/src/lib/learningFlow.js`
- `React-studyflow/frontend/src/lib/learningFlow.test.js`
- `React-studyflow/frontend/src/pages/Chat.jsx`
- `React-studyflow/frontend/src/pages/Learn.jsx`
- `React-studyflow/frontend/src/theme/learning.css`
- `React-studyflow/frontend/src/theme/light.css`
- `React-studyflow/frontend/src/theme/overrides.css`
- `React-studyflow/frontend/src/theme/tokens.css`
- Untracked: `React-studyflow/OPENCODE_WORKFLOW.md`

This snapshot may now be stale. Run `git status --short --branch`, inspect staged/unstaged diffs and recent commits, and do not clean up or overwrite agent changes. Prior successful lint/build results predate these new edits and do not validate them.

## Previous review findings to re-check

These findings were reported earlier and are not automatic authorization to fix. Confirm them against current code before repeating:

- **Learn priority:** Dashboard hero action opened Chat and “Continue learning” linked to topic Notes; last-visited topic was saved from the Notes reader. This may undermine the agreed Learn-first product direction.
- **Calendar layout:** A saved Nov 2026 screenshot showed a large last row after compact sizing; trailing blank cells retained square sizing.
- **Calendar date boundary:** Semester dates were at midnight but compared with the current time, potentially excluding same-day events from Upcoming.
- **Notes wording/error:** Notes said “Everything you have read” while fetching all topics, and a failed topic-detail fetch could appear as an empty note.

## Next tasks

1. Re-establish Git baseline and inspect all new agent changes without editing them.
2. Review the learning-flow change as a whole: authored JSON, client progression, Learn UI, backend session validation/persistence, and tests. Verify answer reasoning on both branches, retries/progression, replay validation, and that personalization adapts delivery without changing course truth.
3. Run targeted frontend flow tests/lint/build and backend tests/checks relevant to changed code. Do not rely on the older successful checks.
4. Review Learn first and Notes second. Compare current screens with the actual UI references. If local servers and a valid local session are available, use the in-app browser; do not assume servers are running or rely on old screenshots as fresh proof.
5. Report confirmed findings with severity, code evidence, verification performed, and coverage gaps. Then wait for the user to choose fixes. Keep fixes surgical if directed.

## Entry points

- Routes/shells: `frontend\src\App.jsx`
- Learn UI: `frontend\src\pages\Learn.jsx`
- Client flow logic/tests: `frontend\src\lib\learningFlow.js`, `frontend\src\lib\learningFlow.test.js`
- Server flow/session validation: `backend\courses\learning.py`
- Session API/persistence: `backend\courses\views.py`, `backend\courses\models.py`
- Authored MTH201 flows: `backend\_content\mth201_learning_flows.json`
- Notes library/reader: `frontend\src\pages\Notes.jsx`, `frontend\src\pages\Topic.jsx`
- Shared app shell: `frontend\src\components\layout\AppShell.jsx`, `Sidebar.jsx`, `TopBar.jsx`
- Deployment/local setup: `DEPLOYMENT_GUIDE.md`
- Design references: `UI\`

## Environment cautions

- Local development uses Django (normally SQLite) with Vite proxying `/api` to local Django. Production uses the configured deployed backend. Check the guide and current environment rather than guessing.
- Probe local servers before browser use. Do not use production accounts or expose credentials.
- Earlier frontend checks passed before the Dec 2 changes, with existing lint warnings and a large-bundle advisory. Run checks again against the current tree.
- The root `README.md` appears stale in places (e.g. describes a TypeScript layout while the current app uses JSX). Prefer inspected source and `DEPLOYMENT_GUIDE.md` for operational details.
