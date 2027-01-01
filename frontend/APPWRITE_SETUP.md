# Appwrite setup

The frontend uses the `euno` database. The academic onboarding flow stores
student information separately from the general `users` collection.

## Google sign-in

Enable Google under **Auth > Settings > OAuth2 Providers** in the Appwrite
console with your Google OAuth client ID and secret. In Google Cloud Console,
add this authorized redirect URI:

```
https://fra.cloud.appwrite.io/v1/account/sessions/oauth2/callback/google/<project-id>
```

Add every web hostname that serves Euno (`localhost`, `127.0.0.1`,
`app.euno.software`) as an Appwrite platform. The frontend starts OAuth with
`account.createOAuth2Session`, returns to `/auth/callback`, verifies a one-time
`state` stored in the browser, and sends failures to `/login?oauth=failed`.
Accounts created through Google follow the same onboarding guard as email
accounts and complete `/onboarding` on first sign-in.

## Disciplines

The public `disciplines` catalog groups glossary terms and courses. Configure it
with collection-level `read("any")` permission and document security disabled.
Add these attributes:

| Key | Type | Required | Size/default |
| --- | --- | --- | --- |
| `name` | string | Yes | 100 |
| `slug` | string | Yes | 100 |
| `icon` | string | No | 50 |
| `color` | string | No | 20 |
| `order` | integer | No | `0` |
| `isActive` | boolean | No | `true` |

Create a unique index on `slug` and a key index on `order`. The restored
document IDs must match the existing `glossary.disciplineId` values:
`computer-science`, `mathematics`, `physics`, and `chemistry`.

## Student profiles

Create a `student_profiles` collection with document security enabled and
authenticated-user create permission. Also add collection-level read permission
for the Euno admin's specific Appwrite user ID; do not grant read to all
authenticated users. Keep each profile document's existing student-only read
and write permissions. Add these attributes:

| Key | Type | Required | Size/default |
| --- | --- | --- | --- |
| `fullName` | string | Yes | 120 |
| `username` | string | Yes | 100 |
| `email` | string | Yes | 320 |
| `university` | string | No | `""` |
| `program` | string | Yes | 200 |
| `discipline` | string | No | `""` |
| `disciplineSlug` | string | No | `""` |
| `avatarFileId` | string | No | `""` |
| `level` | string | Yes | 50 |
| `semester` | string | Yes | 30 |
| `onboardingComplete` | boolean | No | `false` |

Each profile document uses the Appwrite account ID as its document ID. On
creation, the frontend grants that account read and write access to its row.
`university` is optional: onboarding stores the discipline from the Faculty of
Science list and students can add their university later from `/profile`.
Profile pictures are uploaded to the `euno-files` bucket (authenticated users
need create permission), with public read on each avatar file for preview URLs.

## Recommended courses

Create a public `recommended_courses` table (collection-level `read("any")`,
row security disabled) mapping disciplines to catalog courses:

| Key | Type | Required | Size/default |
| --- | --- | --- | --- |
| `disciplineId` | string | Yes | 64 |
| `level` | string | Yes | 20 |
| `semester` | string | Yes | 30 |
| `courseId` | string | Yes | 64 |
| `order` | integer | No | `0` |
| `isActive` | boolean | No | `true` |

Create a unique index on `disciplineId`, `level`, `semester`, `courseId` and a
key index on `disciplineId`, `level`, `semester`. Seeded Computer Science
recommendations follow `content/catalog/cs-ccmas-2023-courses.json` (NUC CCMAS
2023 core/common courses). The existing 200L 1st-semester catalog rows
(`CSC201`, `CSC203`, `CSC215`, `COS201`, `MTH201`) are kept alongside them.

## Course requests

Create a `course_requests` table with row security enabled and collection
permissions `create("users")` plus the Euno admin's user ID for read, update,
and delete. Students can read, update, and delete their own rows on creation.

| Key | Type | Required | Size/default |
| --- | --- | --- | --- |
| `userId` | string | Yes | 36 |
| `userEmail` | string | No | 320 |
| `code` | string | Yes | 20 |
| `title` | string | Yes | 200 |
| `level` | string | No | `""` |
| `semester` | string | No | `""` |
| `discipline` | string | No | `""` |
| `note` | string | No | `""` |
| `status` | string | No | `"pending"` |

Add key indexes on `userId` and `status`. Students submit requests during
onboarding or from `/courses`; admins review them at `/admin/course-requests`.

## Student course selections

Create a `student_courses` collection with document security enabled and
authenticated-user create permission. Also add collection-level read permission
for the Euno admin's specific Appwrite user ID; do not grant read to all
authenticated users. Keep each selection document's existing student-only read
and write permissions. Add:

| Key | Type | Required | Size |
| --- | --- | --- | --- |
| `userId` | string | Yes | 36 |
| `courseId` | string | Yes | 36 |

Create a unique index named `uniq_student_course` on `userId` and `courseId`,
and a key index named `student_courses_user` on `userId`. Each selection row
grants read and write access only to its student.

Existing Euno course records use `level` and `semester` to display catalog
matches. These fields are not a verified university or program curriculum.

The admin collection read permissions are enforced by Appwrite, so only that
user can list student profiles and course selections. The `/admin/users` route
is also restricted in the frontend, but that UI check is not the security
boundary.

## Admin user directory function

The `/admin/users` page lists every registered Appwrite account (including
students who have not finished onboarding) and can delete a student account.
Listing and deletion use the server-side Appwrite Function `euno-admin-users`
in `functions/euno-admin-users/`; the client sends `action: "list"` or
`action: "delete"` with `userId`.

Configure the function with runtime `node-22`, entrypoint `index.js`, build
command `npm install`, execute permission `users`, and scopes:

```
users.read, users.write,
documents.read, documents.write,
files.read, files.write
```

The function accepts only POST requests, checks that the caller's
`x-appwrite-user-id` account email matches the Euno admin email
(`EUNO_ADMIN_EMAIL`, default `ridwanmuhammad2056@gmail.com`), refuses to delete
the admin account, and cleans up the user's `student_profiles`, `users`,
`student_courses`, `course_requests`, `progress`, `learning_sessions`, chat
records, and avatar file before deleting the Appwrite account. Set
`VITE_APPWRITE_ADMIN_FUNCTION_ID` to override the default function ID.

## AI tutor function

The `euno-ai-tutor` Appwrite Function keeps the NVIDIA API key server-side in
the secret function variable `NVIDIA_API_KEY`. `NVIDIA_MODEL` sets the primary
model (default `qwen/qwen4-35b-a3b`) and `NVIDIA_FALLBACK_MODELS` is a
comma-separated list of fallback models used when a model errors, is
rate-limited, times out, or returns empty content (default
`nvidia/nemotron-3-nano-omni-30b-a3b-reasoning,nvidia/nemotron-3.5-super-vl-120b-a12b`).
Deploy `functions/euno-ai-tutor/index.js` with runtime `node-22`, entrypoint
`index.js`, execute permission `users`, and no build command required.
The same function accepts `action: "title"` with the student's first message
to generate a short chat title; replies omit `action` (or send `action: "reply"`).

## Mobile platforms

The React app is wrapped with Capacitor. Add both mobile platforms in the
Appwrite project settings using the package/bundle ID `com.euno.studyflow.mobile`.
Native app verification and password-recovery links intentionally return to
the web app at `https://app.euno.software`; set `VITE_MOBILE_AUTH_ORIGIN` only
when that public app origin changes. The user can then return to the mobile app
and sign in after completing the link in the browser.
