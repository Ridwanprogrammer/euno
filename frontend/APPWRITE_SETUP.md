# Appwrite setup

The frontend uses the `euno` database. The academic onboarding flow stores
student information separately from the general `users` collection.

## Student profiles

Create a `student_profiles` collection with document security enabled and
authenticated-user create permission. Add these attributes:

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
authenticated-user create permission. Add:

| Key | Type | Required | Size |
| --- | --- | --- | --- |
| `userId` | string | Yes | 36 |
| `courseId` | string | Yes | 36 |

Create a unique index named `uniq_student_course` on `userId` and `courseId`,
and a key index named `student_courses_user` on `userId`. Each selection row
grants read and write access only to its student.

Existing Euno course records use `level` and `semester` to display catalog
matches. These fields are not a verified university or program curriculum.
