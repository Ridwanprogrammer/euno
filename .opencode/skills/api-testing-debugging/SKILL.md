---
name: api-testing-debugging
description: API testing and debugging patterns for StudyFlow. Covers curl commands, JWT authentication, React Query debugging, and common API issues.
---

# api-testing-debugging

API testing and debugging patterns for StudyFlow. This skill covers practical commands and techniques for testing the Django API from the React frontend.

## When to Use

When debugging API issues, especially:
- Authentication failures
- CORS errors
- Data not loading in React components
- JWT token issues
- Network tab analysis

## Quick Test Commands

### 1. Test Django is Running

```bash
curl http://localhost:8000/
# Should return Django 404 page (not connection refused)
```

### 2. Test Login (JWT Token)

```bash
# Create test file
echo '{"email":"admin2@test.com","password":"admin123"}' > test_login.json

# Get tokens
curl -X POST http://localhost:8000/api/auth/token/ \
  -H "Content-Type: application/json" \
  -d @test_login.json

# Response:
# {"refresh":"eyJ...", "access":"eyJ..."}
```

### 3. Test Authenticated Request

```bash
# Use access token from step 2
curl http://localhost:8000/api/users/me/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"

# Response:
# {"id":3,"username":"admin2","email":"admin2@test.com",...}
```

### 4. Test Courses Endpoint

```bash
curl http://localhost:8000/api/courses/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

## Common API Issues & Fixes

### 1. "JSON parse error - Expecting property name enclosed in double quotes"

**Cause**: Single quotes in JSON, or missing Content-Type header.

**Fix**: Use double quotes and proper header:
```bash
# WRONG
curl -d "{'email':'test@test.com'}" ...

# CORRECT
curl -H "Content-Type: application/json" -d '{"email":"test@test.com"}' ...
```

### 2. "email: [This field is required.]"

**Cause**: Backend uses email as USERNAME_FIELD, sending username instead.

**Fix**: Send email field:
```javascript
// Frontend
await api.post('/auth/token/', { email: username, password })
```

### 3. CORS Error in Browser

**Symptom**: Console shows "Access to fetch at 'http://localhost:8000' from origin 'http://localhost:5177' has been blocked by CORS policy"

**Fix**: Update Django settings:
```python
# settings.py
CORS_ALLOWED_ORIGINS = [
    "http://localhost:5173",
    "http://localhost:5174", 
    "http://localhost:5175",
    "http://localhost:5176",
    "http://localhost:5177",
]
CORS_ALLOW_CREDENTIALS = True
```

### 4. 401 Unauthorized After Login

**Cause**: Token expired, or not included in request.

**Fix**: 
- Check token storage in localStorage (`studyflow_tokens`)
- Implement token refresh in auth store
- Add Authorization header to api client

### 5. React Query Not Refetching

**Cause**: `staleTime` too long, or query key mismatch.

**Fix**: Check query config:
```javascript
useQuery({
  queryKey: ['courses'],  // Must match exactly
  staleTime: 1000 * 60 * 5,  // 5 minutes
  retry: 1,
  refetchOnWindowFocus: false,
})
```

## Debugging React Query

### Enable DevTools (Browser Extension)
- Install "React Query DevTools" browser extension
- Shows all queries, cache state, mutations

### Console Logging
```javascript
const { data, isLoading, error } = useQuery({
  queryKey: ['courses'],
  queryFn: async () => {
    console.log('Fetching courses...');
    const response = await api.get('/courses/');
    console.log('Response:', response.data);
    return unwrapList(response.data);
  },
});
```

### Network Tab Analysis
1. Open DevTools → Network
2. Filter by "fetch" or "XHR"
3. Check:
   - Request URL (correct endpoint?)
   - Request Headers (Authorization included?)
   - Response Status (200, 401, 403, 500?)
   - Response Body (error details?)

## React Query Cache Management

### Invalidate Cache (after mutation)
```javascript
const queryClient = useQueryClient();

const mutation = useMutation({
  mutationFn: (newCourse) => api.post('/courses/', newCourse),
  onSuccess: () => {
    queryClient.invalidateQueries({ queryKey: ['courses'] });
  },
});
```

### Manual Cache Update
```javascript
queryClient.setQueryData(['courses'], (old) => {
  return [...old, newCourse];
});
```

## Frontend Debugging Commands

### Check LocalStorage Tokens
```javascript
// In browser console
JSON.parse(localStorage.getItem('studyflow_tokens'))
// Returns: { access: "eyJ...", refresh: "eyJ..." }
```

### Clear Tokens (Force Re-login)
```javascript
localStorage.removeItem('studyflow_tokens')
// Refresh page → should redirect to /login
```

### Check Current Route
```javascript
// In browser console
window.location.pathname
```

### Test API from Browser Console
```javascript
// Using the same api client as the app
fetch('http://localhost:8000/api/courses/', {
  headers: {
    'Authorization': `Bearer ${JSON.parse(localStorage.getItem('studyflow_tokens'))?.access}`
  }
}).then(r => r.json()).then(console.log)
```

## Production vs Development

| Aspect | Development | Production |
|--------|-------------|------------|
| Frontend URL | http://localhost:5177 | https://yourdomain.com |
| Backend URL | http://localhost:8000 | https://api.yourdomain.com |
| CORS Origins | localhost ports | Production domain only |
| Debug | DEBUG=True | DEBUG=False |
| Static Files | Vite dev server | Nginx/CDN |

## Quick Health Check Script

```bash
#!/bin/bash
echo "=== StudyFlow Health Check ==="

echo "1. Backend running?"
curl -s http://localhost:8000/ | grep -q "Django" && echo "✓ Backend up" || echo "✗ Backend down"

echo "2. Login works?"
TOKEN=$(curl -s -X POST http://localhost:8000/api/auth/token/ \
  -H "Content-Type: application/json" \
  -d '{"email":"admin2@test.com","password":"admin123"}' | jq -r .access)

if [ "$TOKEN" != "null" ] && [ -n "$TOKEN" ]; then
  echo "✓ Login works"
  echo "3. Authenticated request?"
  curl -s http://localhost:8000/api/users/me/ -H "Authorization: Bearer $TOKEN" | jq .id && echo "✓ Auth works"
else
  echo "✗ Login failed"
fi

echo "4. Frontend running?"
curl -s http://localhost:5177/ | grep -q "StudyFlow" && echo "✓ Frontend up" || echo "✗ Frontend down"

echo "=== Done ==="
```