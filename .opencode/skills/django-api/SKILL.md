---
name: django-api
description: Django REST Framework API best practices for StudyFlow backend. Covers authentication, endpoints, serializers, views, and permissions.
---

# django-api

Django REST Framework API best practices for the StudyFlow backend. This skill covers the API endpoints, authentication, and patterns used by the React frontend.

## When to Use

When building or reviewing Django API endpoints for StudyFlow, especially:
- New API endpoints for React frontend
- Authentication and permission patterns
- Serializer and view patterns
- API response formatting

## API Endpoints

### Authentication Endpoints

| Endpoint | Method | Description | Auth Required |
|----------|--------|-------------|---------------|
| `/api/auth/token/` | POST | JWT token login (email + password) | No |
| `/api/auth/token/refresh/` | POST | Refresh access token | No |
| `/api/auth/token/verify/` | POST | Verify token validity | No |
| `/api/register/` | POST | Register new user | No |
| `/api/users/me/` | GET | Get current user profile | Yes |

**Login pattern** (critical fix):
```javascript
// Frontend sends email, not username
// Backend uses email as USERNAME_FIELD
await api.post('/auth/token/', { email: username, password })
```

### User & Profile Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/users/me/` | GET | Get authenticated user profile |
| `/api/users/me/` | PATCH | Update user profile |
| `/api/profile/` | GET/PATCH | User profile management |

### Course Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/courses/` | GET | List all courses (with filtering, search) |
| `/api/courses/{id}/` | GET | Retrieve single course |
| `/api/courses/` | POST | Create new course (admin only) |

### Query Patterns (React Query)

```javascript
// Standard query pattern
useQuery({
  queryKey: ['courses'],
  queryFn: async () => {
    const response = await api.get('/courses/')
    return unwrapList(response.data)
  },
  staleTime: 1000 * 60 * 5, // 5 minutes
  retry: 1,
  refetchOnWindowFocus: false,
})
```

## Error Handling

Standard API error format:
```json
{"field": ["Error message"]}
```

**Frontend handling**:
- Display field-specific errors
- Show generic error for unexpected responses
- Handle 401 (redirect to login) and 403 (access denied)

## Recent Fixes (Oct 2026)

1. **Auth email field**: Frontend now sends `email` instead of `username` because backend User model uses `email` as `USERNAME_FIELD`
2. **CORS**: Ensure Django CORS settings allow frontend origin
3. **Caching**: React Query staleTime of 5 minutes for course listings