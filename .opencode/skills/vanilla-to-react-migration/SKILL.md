---
name: vanilla-to-react-migration
description: Migration patterns from vanilla JS prototype to React + Django stack. Covers common pitfalls, auth integration, component patterns, and testing strategies.
---

# vanilla-to-react-migration

Migration patterns from vanilla JS prototype to React + Django stack. This skill documents the specific challenges and solutions encountered during the StudyFlow migration.

## When to Use

When migrating from vanilla JS to React + Django, especially:
- Handling authentication differences
- Converting DOM manipulation to React patterns
- Fixing common migration issues
- Setting up dev/prod environments

## Key Migration Challenges & Solutions

### 1. Authentication: Email vs Username

**Problem**: Django backend uses `email` as `USERNAME_FIELD`, but vanilla JS prototype sent `username`.

**Solution**: Update frontend login to send email field:
```javascript
// Old (vanilla JS)
await api.post('/auth/token/', { username, password })

// New (React)
await api.post('/auth/token/', { email: username, password })
```

**Files affected**: `src/stores/authStore.jsx`

### 2. Key Prop Warnings

**Problem**: Vanilla JS used array indices for list rendering, React requires unique keys.

**Solution**: Always use stable unique IDs from data:
```jsx
// WRONG
{items.map((item, i) => <Component key={i} item={item} />)}

// CORRECT
{items.map((item) => <Component key={item.id} item={item} />)}
```

**Fixed files**:
- `src/pages/Chat.jsx` - quickPrompts, messages
- `src/pages/Glossary.jsx` - worked_examples
- `src/pages/Courses.jsx` - skeleton cards
- `src/pages/CourseDetail.jsx` - skeleton topics
- `src/pages/Topic.jsx` - outline anchors

### 3. CSS Import Order (Tailwind v4)

**Problem**: `@import` must come before `@tailwind` directives.

**Solution**: Reorder in `index.css`:
```css
@import "tailwindcss";
@reference "tailwindcss";

@tailwind base;
@tailwind components;
@tailwind utilities;
```

### 4. Blank Page (Root Element Empty)

**Problem**: Conflicting SCSS import in `main.jsx` prevented React from mounting.

**Solution**: Remove `import "./main.scss"` from `main.jsx` - Tailwind is imported via `index.css`.

### 5. Port Conflicts (Vite Dev Server)

**Problem**: Ports 5173-5176 often in use.

**Solution**: Vite auto-increments. Check actual port in terminal output.
- Current: `http://localhost:5177`
- Use `--port` flag to force specific port if needed

### 6. CORS Issues

**Problem**: Django blocks frontend requests.

**Solution**: Ensure `CORS_ALLOWED_ORIGINS` in Django settings:
```python
CORS_ALLOWED_ORIGINS = [
    "http://localhost:5173",
    "http://localhost:5174",
    "http://localhost:5175",
    "http://localhost:5176",
    "http://localhost:5177",
    "http://127.0.0.1:5173",
]
```

### 7. Dev vs Production Build Differences

**Dev**: Vite serves on port 5177, hot reload enabled
**Prod**: `npm run build` outputs to `dist/`, served by Django static files or nginx

## Component Migration Patterns

### Vanilla JS → React

| Vanilla JS Pattern | React Pattern |
|-------------------|---------------|
| `document.querySelector()` | `useRef` + `ref` prop |
| `element.addEventListener()` | `useEffect` with cleanup |
| `element.classList.add()` | State + conditional className |
| `innerHTML = ...` | JSX with state variables |
| `fetch()` in global scope | `useQuery` / `useMutation` (React Query) |

### State Management

```javascript
// Vanilla: Global variables
let currentUser = null;
let courses = [];

// React: Context + hooks
const { user, login } = useAuth();
const { data: courses } = useQuery({ queryKey: ['courses'] });
```

## Testing Strategy

### Manual Testing Checklist

- [ ] Login with email/password works
- [ ] JWT token stored in localStorage
- [ ] Protected routes redirect to login
- [ ] Dashboard loads courses
- [ ] Course detail shows topics
- [ ] Topic page renders markdown
- [ ] Glossary search/filter works
- [ ] Chat sends/receives messages
- [ ] Light/dark mode toggle
- [ ] Responsive at 375px, 768px, 1024px, 1440px

### Common Console Errors to Fix

1. **Key prop warnings** → Use unique IDs
2. **CORS errors** → Check Django CORS settings
3. **401 Unauthorized** → Check token refresh logic
4. **React Query stale data** → Check `staleTime` config
5. **Hydration mismatches** → Check SSR vs client rendering

## Deployment Notes

### Backend (Django)
```bash
cd React-studyflow/backend
python manage.py collectstatic
python manage.py migrate
gunicorn config.wsgi:application
```

### Frontend (React)
```bash
cd React-studyflow/frontend
npm run build
# Deploy dist/ to static hosting or Django static files
```

### Environment Variables

**Frontend (.env)**:
```
VITE_API_URL=http://localhost:8000/api
```

**Backend (.env)**:
```
SECRET_KEY=...
DEBUG=False
ALLOWED_HOSTS=yourdomain.com
CORS_ALLOWED_ORIGINS=https://yourdomain.com
```

## Post-Migration Reference (Ongoing)

### Auth Pattern (Always Use)
- Frontend sends `email` field for login
- Backend User model uses `email` as `USERNAME_FIELD`
- JWT access/refresh tokens in localStorage

### Key Prop Pattern (Every List)
- Always use `key={item.id}` not `key={index}`
- For messages: `key={msg-${index}-${role}}`
- For skeletons: `key={skeleton-${index}}`

### Tailwind v4 Import Order (Every CSS Change)
```css
@import "tailwindcss";
@reference "tailwindcss";
@tailwind base;
@tailwind components;
@tailwind utilities;
```

### CORS (Every New Port)
- Add new Vite port to Django `CORS_ALLOWED_ORIGINS`
- Include both `localhost` and `127.0.0.1`

### Deployment Checklist
- `npm run build` → `dist/` output
- Django `collectstatic`
- Update `ALLOWED_HOSTS` and `CORS_ALLOWED_ORIGINS` for production
- Set `DEBUG=False` and strong `SECRET_KEY`