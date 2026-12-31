# Euno - Adaptive Learning Platform

Euno is a focused study workspace for FUGUS 200-level Computer Science courses: structured notes, guided learning flows, a searchable glossary, progress tracking, and an AI tutor. It runs in the browser or as a Windows desktop app.

> **Note:** Euno no longer has a Django/PostgreSQL backend. Auth, data, files and AI all run on **Appwrite**. See [frontend/APPWRITE_SETUP.md](frontend/APPWRITE_SETUP.md) for the full backend setup. Read [AGENTS.md](AGENTS.md) before changing onboarding, the course catalog or the study profile.

## Stack

| Layer | Technology |
|---|---|
| UI | React 19, Vite 8, React Router 7 (JSX) |
| Styling | Tailwind CSS v4, custom design tokens (light canvas + navy accents), Sass |
| State / data | Zustand, TanStack Query, Appwrite SDK |
| Content | react-markdown, KaTeX, Mermaid |
| Backend | Appwrite - Auth, Database, Storage, Functions |
| AI tutor | `euno-ai-tutor` Appwrite Function calling the NVIDIA API (key stored as a function secret) |
| Desktop | Electron 45 + electron-builder (Windows NSIS and portable `.exe`) |
| Mobile | Capacitor 9 for Android and iOS, built by Codemagic |
| Hosting | Two static sites from this repository: `website/` and `frontend/` |

## Repository layout

```
Euno/
├── website/                # Marketing landing/features site → euno.software
│   ├── src/                 # Marketing pages, shell and styles
│   └── public/              # Marketing-only logo, font and hero image
├── frontend/               # React + Vite app (the product)
│   ├── src/
│   │   ├── components/     # Shared UI and app layout
│   │   ├── pages/          # Dashboard, Courses, Topic, Learn, Chat, Glossary, ...
│   │   ├── lib/            # Appwrite service, data helpers, learning flows
│   │   ├── stores/         # Zustand auth store
│   │   ├── theme/          # Design tokens and theme styles
│   │   └── config/         # Institution branding and feature flags
│   ├── electron/           # Desktop shell (main + preload)
│   ├── functions/          # Appwrite Function: euno-ai-tutor
│   ├── public/             # Icons, fonts, locally hosted media, PWA manifest
│   └── .env.example        # Appwrite environment variables
├── content/
│   ├── flows/              # Guided-learning scripts and payloads
│   └── media/              # Media manifest
├── init-db/                # Legacy SQL from the pre-Appwrite stack
├── generate_courses_json.py # Regenerates the course JSON used for seeding
├── ATTRIBUTION.md          # Third-party asset credits
└── TODO.md                 # UI work log
```

## Features

- **Courses and topics** - 4 disciplines, 4 courses, 42 seeded topics with Markdown notes, math (KaTeX) and diagrams (Mermaid)
- **Guided learning flows** - step-by-step lessons with concept state and misconception tracking (currently MTH201 topics)
- **Glossary** - 26 searchable, categorized terms with formal definitions and worked examples
- **Progress** - per-topic completion, bookmarks, personal notes and a progress overview
- **AI tutor** - course-aware chat sessions, streaming-style responses and export, backed by an Appwrite Function
- **Accounts** - email/password sign-up with verification, password recovery, profile settings and protected routes
- **Calendar** - semester events on their real dates
- **PWA** - light-only interface with navy accents, responsive layout, installable manifest and app icons
- **Desktop** - the same app packaged as a Windows app via Electron
- **Mobile** - the same React app packaged in Android and iOS shells via Capacitor

## Quick start

Prerequisites: **Node.js 20.19+** (or 22+) and npm. No local database is needed.

```bash
git clone https://github.com/Ridwanprogrammer/euno.git
cd euno/frontend
npm install
cp .env.example .env       # Appwrite values are in .env.example
npm run dev                # http://localhost:5173
```

The app talks directly to the hosted Appwrite project, so it works without a backend process. You can use the committed example values for the public Appwrite project, but a real `.env` is never committed.

The marketing site is a separate Vite project:

```bash
cd ../website
npm ci
npm run dev
```

The marketing site's app links default to `https://app.euno.software`; set
`VITE_APP_URL` when previewing against a different app deployment.

### Environment variables

| Variable | Purpose |
|---|---|
| `VITE_APPWRITE_ENDPOINT` | Appwrite API endpoint (`https://fra.cloud.appwrite.io/v1`) |
| `VITE_APPWRITE_PROJECT_ID` | Appwrite project ID |
| `VITE_APPWRITE_DATABASE_ID` | Database ID (`euno`) |
| `VITE_APPWRITE_BUCKET_ID` | Storage bucket (`euno-files`) |
| `VITE_APPWRITE_AI_FUNCTION_ID` | AI tutor function (`euno-ai-tutor`) |

The NVIDIA API key is **not** a frontend variable - it lives in the function's secret variables in Appwrite.

### Appwrite backend

The `euno` project has 10 collections: `users`, `disciplines`, `courses`, `topics`, `progress`, `learning_sessions`, `glossary`, `chat_sessions`, `messages`, `ai_usage_logs`. Catalog collections are publicly readable; user collections use document-level permissions. Full collection schemas, indexes, permissions and deployment history are in [frontend/APPWRITE_SETUP.md](frontend/APPWRITE_SETUP.md).

## Commands

Run these from `frontend/`:

| Command | Description |
|---|---|
| `npm run dev` | Vite dev server on port 5173 |
| `npm run build` | Production build into `dist/` |
| `npm run preview` | Preview the production build |
| `npm run lint` | Oxlint |
| `npm run electron:dev` | Electron + Vite with hot reload |
| `npm run electron:build:dir` | Unpacked Windows app in `release/desktop/` |
| `npm run electron:build` | Windows installer + portable `.exe` |

See [frontend/DESKTOP.md](frontend/DESKTOP.md) for desktop details, including the local HTTP origin the packaged app uses to call Appwrite.

## Mobile development

The mobile app uses Capacitor with the permanent package/bundle ID
`com.euno.studyflow.mobile`. The Android and iOS native projects live under
`frontend/android/` and `frontend/ios/`; the app itself remains React/JavaScript.

Run `npm ci` and then `npm run mobile:sync` from `frontend/` to build the web
assets and sync them into the native projects. Android can be built locally
with its SDK and Gradle wrapper. iOS builds require macOS/Xcode or Codemagic.

The repository-root `codemagic.yaml` contains manual workflows for a debug
Android APK and a development-signed iOS IPA; it does not publish to either
store. Connect the repository in Codemagic and start either workflow manually.
Android builds need no local SDK setup. For iPhone installation, configure an
Apple development certificate and provisioning profile in Codemagic, with the
iPhone registered in that profile. Add the Android and iOS app IDs as platforms
in the Appwrite project. Native email verification and password-recovery links
return to the web app.

## Deployment

- **Marketing site (`euno.software`):** deploy `website/` as its own static site. Run `npm ci && npm run build` in that directory and publish `dist/`.
- **App (`app.euno.software`):** deploy `frontend/` as a separate static site. Run `npm ci && npm run build` in that directory and publish `dist/`; set the `VITE_APPWRITE_*` variables only for this deployment.
- **Netlify:** create two sites connected to this repository and set their base directories to `website` and `frontend`, respectively. Add both custom domains to their corresponding sites. Each directory includes its own `_redirects` SPA fallback.
- **Appwrite:** register `app.euno.software` as the app's web platform and use that domain for email verification and password-recovery redirects.
- **Desktop:** `npm run electron:build` produces the Windows installer and portable executable in `frontend/release/desktop/`.
- **AI:** the `euno-ai-tutor` function is deployed in Appwrite; its model and secret are configured in the console.

## Contributing

1. Fork the repository and create a feature branch.
2. Make your change and run `npm run lint` and `npm run build` in `frontend/`.
3. Commit and push the branch, then open a pull request.

## License

MIT, as stated in the original project documentation. No `LICENSE` file is checked in yet.

## Acknowledgments

- NVIDIA API for model access
- Appwrite for auth, data, storage and functions
- Django REST Framework and PostgreSQL powered the earlier version of this project
- React, Vite, Tailwind CSS, KaTeX and Mermaid
