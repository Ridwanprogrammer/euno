---
name: project-setup
description: StudyFlow project structure and setup commands. Covers running frontend/backend, environment configuration, and common development workflows.
---

# project-setup

StudyFlow project structure and setup commands. This skill covers the complete development environment for the React + Django application.

## When to Use

When setting up or working with the StudyFlow project, especially:
- Starting development servers
- Configuring environment variables
- Understanding project structure
- Running tests or builds

## Project Structure

```
Study/
├── design-system/studyflow/        # Design system source of truth
│   └── MASTER.md                   # Design tokens (colors, fonts, spacing)
├── React-studyflow/                # React + Django project
│   ├── frontend/                   # React + Vite + Tailwind v4
│   │   ├── src/
│   │   │   ├── components/
│   │   │   │   ├── ui/             # Reusable UI components
│   │   │   │   │   ├── Button.jsx
│   │   │   │   │   ├── Card.jsx
│   │   │   │   │   ├── Input.jsx
│   │   │   │   │   ├── Badge.jsx
│   │   │   │   │   ├── Modal.jsx
│   │   │   │   │   ├── Avatar.jsx
│   │   │   │   │   ├── Progress.jsx
│   │   │   │   │   ├── Tooltip.jsx
│   │   │   │   │   └── Icons.tsx
│   │   │   │   └── layout/         # Layout components
│   │   │   │       ├── Sidebar.jsx
│   │   │   │       ├── TopBar.jsx
│   │   │   │       └── PageContainer.jsx
│   │   │   ├── pages/              # Page components
│   │   │   │   ├── Dashboard.jsx
│   │   │   │   ├── Courses.jsx
│   │   │   │   ├── CourseDetail.jsx
│   │   │   │   ├── Topic.jsx
│   │   │   │   ├── Glossary.jsx
│   │   │   │   ├── Chat.jsx
│   │   │   │   ├── Login.jsx
│   │   │   │   └── Register.jsx
│   │   │   ├── stores/             # State management
│   │   │   │   └── authStore.jsx
│   │   │   ├── lib/                # Utilities
│   │   │   │   └── api.js
│   │   │   ├── index.css           # Tailwind + design tokens
│   │   │   ├── main.jsx            # Entry point
│   │   │   └── App.jsx             # Routes
│   │   ├── package.json
│   │   └── vite.config.js
│   └── backend/                    # Django + DRF
│       ├── config/                 # Django settings
│       ├── core/                   # Users, auth, profiles
│       ├── courses/                # Courses, topics, glossary
│       ├── manage.py
│       └── requirements.txt
└── studyflow/                      # Vanilla JS prototype (legacy)
```

## Development Commands

### Start All Services

```bash
# Terminal 1: Backend
cd React-studyflow/backend
python manage.py runserver 8000

# Terminal 2: Frontend
cd React-studyflow/frontend
npm run dev
# Check terminal for actual port (e.g., 5177)
```

### Install Dependencies

```bash
# Frontend
cd React-studyflow/frontend
npm install

# Backend
cd React-studyflow/backend
pip install -r requirements.txt
```

### Build for Production

```bash
cd React-studyflow/frontend
npm run build
# Outputs to dist/
```

### Database Operations

```bash
cd React-studyflow/backend
python manage.py migrate
python manage.py makemigrations
python manage.py createsuperuser
```

## Environment Configuration

### Frontend (.env in frontend/)

```env
VITE_API_URL=http://localhost:8000/api
```

### Backend (.env in backend/)

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
CORS_ALLOWED_ORIGINS=http://localhost:5173,http://localhost:5174,http://localhost:5175,http://localhost:5176,http://localhost:5177
DATABASE_URL=sqlite:///db.sqlite3
```

## Common Workflows

### 1. Add New API Endpoint

1. Add view in `backend/core/views.py` or `backend/courses/views.py`
2. Add serializer in `backend/core/serializers.py`
3. Register URL in `backend/core/urls.py` or `backend/courses/urls.py`
4. Add query/mutation in `frontend/src/lib/api.js`
5. Use in React component with `useQuery`/`useMutation`

### 2. Add New UI Component

1. Create component in `frontend/src/components/ui/`
2. Use design tokens from `design-system/studyflow/MASTER.md`
3. Export from `frontend/src/components/ui/index.js` (if exists)
4. Import and use in pages

### 3. Fix Key Prop Warning

```bash
# Search for index-based keys
grep -rn "key={i}" frontend/src/pages/
# Replace with unique IDs
```

### 4. Debug Authentication

```bash
# Check tokens in browser console
localStorage.getItem('studyflow_tokens')

# Test API directly
curl -X POST http://localhost:8000/api/auth/token/ \
  -H "Content-Type: application/json" \
  -d '{"email":"admin2@test.com","password":"admin123"}'
```

## Demo Credentials

| Role | Email | Password |
|------|-------|----------|
| Admin | admin2@test.com | admin123 |

## Port Reference

| Service | Default Port | Actual (Current) |
|---------|-------------|------------------|
| Frontend (Vite) | 5173 | 5177 (auto-incremented) |
| Backend (Django) | 8000 | 8000 |

## Key Files to Know

| File | Purpose |
|------|---------|
| `design-system/studyflow/MASTER.md` | Design tokens source of truth |
| `frontend/src/index.css` | Tailwind config + custom utilities |
| `frontend/src/stores/authStore.jsx` | Auth state + JWT handling |
| `frontend/src/lib/api.js` | API client with interceptors |
| `backend/core/models.py` | User model (email as USERNAME_FIELD) |
| `backend/config/settings.py` | Django settings (CORS, auth) |

## Troubleshooting Quick Reference

| Issue | Check |
|-------|-------|
| Blank page | Console errors, `main.jsx` imports, `index.css` order |
| Login fails | Backend running? CORS? Email field sent? |
| Data not loading | Network tab, React Query DevTools, API response |
| Styles broken | Tailwind v4 import order, design token variables |
| Port in use | Check terminal for actual Vite port |