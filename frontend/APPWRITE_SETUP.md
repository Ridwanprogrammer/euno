# Euno — Appwrite migration setup

## Phase 1 complete (done in this repo)

- Django backend zipped to `../backups/django-backend-backup-2026-12-06.zip`
  (everything except `venv` — restore with `pip install -r requirements.txt`).
- Frontend disconnected from Django: Vite `/api` proxy removed, all
  `VITE_API_URL` / Render / Railway backend URLs removed, deployment configs cleaned.
- `appwrite@29.5.0` installed and new service layer created at `src/lib/appwrite.js`.
- `.env`, `.env.example`, `.env.production` now carry Appwrite variables only.
- App branding now uses **Euno** across the frontend, PWA manifest, UI copy,
  package name, and deployment configuration.

## Phase 2 complete — provisioned via Appwrite MCP (Dec 6, 2026)

Target project: **Euno** (`6b1546450015c0ecafff`), region **FRA**, endpoint
`https://fra.cloud.appwrite.io/v1`.

- Database `euno` + all 10 collections below (97 attributes, 16 indexes)
- Storage bucket `euno-files` with per-file security
- Web platform `localhost` registered
- Email/Password auth enabled
- Catalog collections readable by anyone; user collections use per-document permissions
- `.env`, `.env.example`, `.env.production` point at the project
- `npm run dev` running at `http://localhost:5173`

### Auth features added
- Sign-up sends a verification email → `/verify-email?userId=...&secret=...`
- Login shows a verification warning with **Resend email**
- **Forgot password** → `/forgot-password` sends a recovery link → `/reset-password?userId=...&secret=...`
- Password-strength meter on registration
- Appwrite sends transactional verification/recovery emails by default; customising
  the email template/branding requires an SMTP provider in the console.

## Phase 3 complete — data, pages and AI

- Seeded from `backend/_content/*.json` into Appwrite: 4 disciplines, 4 courses,
  42 topics (including learning flows), 26 glossary terms.
- All pages migrated off the old `api.js` shim to `src/lib/appwrite.js` +
  `src/lib/eunoData.js` (the shim was deleted).
- `euno-ai-tutor` Appwrite Function (Node 22) deployed and built successfully.
  The NVIDIA key is stored as a **secret function variable** (`NVIDIA_API_KEY`);
  the frontend only calls the function via `functions.createExecution`.
- Production Web platform `euno.software` registered.

### AI tutor notes
- Working model: `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning`
  (set in the function's `NVIDIA_MODEL` variable — older Nemotron models are retired).
- Function uses a native `Response` so the body reaches the SDK; verified with a
  direct execution returning a full Markdown answer.
- Fixed chat blank-page crash: `toLocaleTimeString` used `minute: '2'` instead of `'2-digit'`.

### Still to do
1. Add `www.euno.software` as a platform if that host is also used.
2. Deploy the frontend to `euno.software`.

## Collections (IDs matter — code references them)

Attributes are inferred from the Django models in `backend/` (the zipped backup has
the full source). Appwrite has no generic JSON attribute here, so JSON fields are
stored as long strings (`s:16384`) and parsed in the app.

| Collection ID | Key attributes (name : type) | Indexes |
|---|---|---|
| `users` | `username`:string, `university`:string, `department`:string, `level`:string, `bio`:string, `avatarUrl`:string, `theme`:string, `preferredCourses`:json, `lastActive`:datetime | unique `email` |
| `disciplines` | `name`:string, `slug`:string, `icon`:string, `color`:string, `order`:integer, `isActive`:boolean | unique `slug` |
| `courses` | `code`:string, `title`:string, `description`:string, `disciplineId`:string, `level`:string, `semester`:string, `credits`:integer, `order`:integer, `isActive`:boolean | unique `code`, `isActive` |
| `topics` | `courseId`:string, `topicId`:string, `title`:string, `notes`:string, `learningGuide`:json, `order`:integer, `estimatedReadTime`:integer, `isActive`:boolean | `courseId`, `topicId` |
| `progress` | `userId`:string, `topicId`:string, `isCompleted`:boolean, `completionPercentage`:integer, `timeSpent`:integer, `isBookmarked`:boolean, `bookmarkedAt`:datetime, `personalNotes`:string, `startedAt`:datetime, `completedAt`:datetime | `userId`, `topicId` |
| `learning_sessions` | `userId`:string, `topicId`:string, `currentNodeId`:string, `responses`:json, `conceptStates`:json, `misconceptions`:json, `pendingChoiceId`:string, `isCompleted`:boolean | `userId`, `topicId` |
| `glossary` | `term`:string, `slug`:string, `shortDefinition`:string, `fullDefinition`:string, `formalDefinition`:string, `disciplineId`:string, `category`:string, `relatedCourses`:json, `relatedTopics`:json, `relatedTerms`:json, `workedExamples`:json, `difficulty`:string, `isFeatured`:boolean, `viewCount`:integer | `term`, `category`, `isFeatured` |
| `chat_sessions` | `userId`:string, `courseId`:string, `topicId`:string, `title`:string, `isArchived`:boolean, `isPinned`:boolean, `messageCount`:integer, `totalTokensUsed`:integer, `lastMessageAt`:datetime | `userId`, `lastMessageAt` |
| `messages` | `sessionId`:string, `role`:string, `content`:string, `attachments`:json, `modelUsed`:string, `tokensUsed`:integer, `generationTimeMs`:integer, `isRegenerated`:boolean, `parentMessageId`:string, `isHelpful`:boolean, `feedbackText`:string | `sessionId` |
| `ai_usage_logs` | `userId`:string, `sessionId`:string, `model`:string, `endpoint`:string, `promptTokens`:integer, `completionTokens`:integer, `totalTokens`:integer, `latencyMs`:integer, `statusCode`:integer, `errorMessage`:string, `courseId`:string, `topicId`:string | `userId` |

Appwrite adds `$id`, `$createdAt`, `$updatedAt`, `$permissions` automatically — no need to
define `created_at`/`updated_at` yourself.

### Permissions (quick start)
- **Catalog collections** (`disciplines`, `courses`, `topics`, `glossary`):
  read = `Role.any()`, create/update/delete = `Role.team('admins')` or keep console-only.
- **User-owned collections** (`progress`, `learning_sessions`, `chat_sessions`, `messages`,
  `ai_usage_logs`, `users`): enable document-level permissions; use
  `Permission.read/write(Role.user(userId))` when creating docs (helpers accept `permissions`).

## Phase 2 — migrate the pages (next)

`src/lib/api.js` is now a shim that throws a descriptive error. These files still import it
and must be switched to `src/lib/appwrite.js` helpers:

`authStore.jsx`, `CommandPalette.jsx`, `Topic.jsx`, `Progress.jsx`, `Notes.jsx`,
`Learn.jsx`, `Glossary.jsx`, `Dashboard.jsx`, `Courses.jsx`, `CourseDetail.jsx`, `Chat.jsx`.

Suggested order: **authStore → Courses/Topics → Progress → Glossary → Chat**.
AI chat currently calls Django endpoints; those need an Appwrite Function (or the AI
provider called from a Function) since Appwrite does not run arbitrary Python itself.
