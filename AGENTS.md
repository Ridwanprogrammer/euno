# Euno project rules

These rules describe the product decisions for onboarding, the course catalog and the study profile. Read them before changing anything in those areas.

## Onboarding
- Students enter their **discipline** from a list of BSc Faculty of Science disciplines (not free text), their **level** (100L-400L for now) and their **semester**.
- **Do not ask for a university during onboarding.** University is added later from the Profile page as a recommended prompt when the student already has a profile picture / profile.
- After step one, show the student **recommended courses** for their discipline, level and semester, and let them select the ones they take. Allow switching between 1st and 2nd semester so they can add courses from both semesters at their level.
- Students can open **Browse all courses** (catalog search) to add any course, including carry-over courses or courses outside their department (for example MTH201 for a Computer Science student).
- Students can **request a missing course** from the catalog search (during onboarding or after login). Submitting a request must not trap the student: they can enter the app with a request even if no catalog course matched.
- If a discipline has **no recommended courses**, say so clearly and offer catalog search and the course request option.
- **Do not delete existing catalog courses**, especially the original 200L 1st semester courses (CSC201, CSC203, CSC215, COS201, MTH201). New NUC courses are added alongside them.

## Catalog
- Current focus is **BSc Computer Science, 100L-400L, both semesters**.
- Course additions follow the **NUC CCMAS 2023 Computing** core/common structure (see `content/catalog/cs-ccmas-2023-courses.json`). Semester placement follows the odd/even code convention and NUC-aligned handbooks; SIWES runs in the long vacation.
- The catalog is a recommendation, not a university-verified curriculum. Keep that wording visible where recommendations are presented.
- Course content/topics are added later. Newly added courses with no topics must show a clear "content coming soon" state, not a broken empty page.
- Recommended courses are stored in the `recommended_courses` table (disciplineId, level, semester, courseId, order) so shared courses (GST/MTH/PHY/STA) can be recommended to multiple disciplines without duplicating course rows.

## Courses and requests after login
- Students can add or remove courses after onboarding from My Courses (`/courses`) and request missing courses there too.
- Course requests go to the `course_requests` table (userId, code, title, level, semester, discipline, note, status). Students see their own requests; admins review them at `/admin/course-requests`.

## Profile
- `/profile` is the student profile page: profile picture upload, full name, username, discipline, level, semester, and an **optional university field** presented as a recommendation prompt.
- The avatar is uploaded to Appwrite Storage (`euno-files` bucket) and stored as `avatarFileId` on `student_profiles`. Fall back to initials when no photo exists.

## Removed features
- **Do not add calendar or notification features.** The calendar page, `/calendar` navigation, topbar notification bell, deadline popovers, dashboard upcoming dates, and notification settings toggle were intentionally removed. `/calendar` redirects to the dashboard for old links.

## Backend
- Appwrite is the backend (`euno` database). Collections/tables: `student_profiles`, `student_courses`, `recommended_courses`, `course_requests`, `courses`, `disciplines`, etc.
- Keep existing course rows and their codes intact because student selections and routes reference course codes.
