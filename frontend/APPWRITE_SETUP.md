# Appwrite setup

The frontend uses the `euno` database. The academic onboarding flow stores
student information separately from the general `users` collection.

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
| `university` | string | Yes | 200 |
| `program` | string | Yes | 200 |
| `level` | string | Yes | 50 |
| `semester` | string | Yes | 30 |
| `onboardingComplete` | boolean | No | `false` |

Each profile document uses the Appwrite account ID as its document ID. On
creation, the frontend grants that account read and write access to its row.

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

## Mobile platforms

The React app is wrapped with Capacitor. Add both mobile platforms in the
Appwrite project settings using the package/bundle ID `com.euno.studyflow.mobile`.
Native app verification and password-recovery links intentionally return to
the web app at `https://app.euno.software`; set `VITE_MOBILE_AUTH_ORIGIN` only
when that public app origin changes. The user can then return to the mobile app
and sign in after completing the link in the browser.
