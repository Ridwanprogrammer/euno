import { Routes, Route, Navigate, Outlet, useLocation, NavLink } from 'react-router-dom'
import { AuthProvider } from './stores/authStore'
import { AppShell } from './components/layout/AppShell'
import { ChatPageContainer } from './components/layout/ChatPageContainer'
import { ProtectedRoute, PublicOnlyRoute } from './components/ProtectedRoute'
import { Dashboard } from './pages/Dashboard'
import { Courses } from './pages/Courses'
import { CourseDetail } from './pages/CourseDetail'
import { Topic } from './pages/Topic'
import { Learn } from './pages/Learn'
import { Glossary } from './pages/Glossary'
import { Chat } from './pages/Chat'
import { Notes } from './pages/Notes'
import { PastQuestions } from './pages/PastQuestions'
import { ProgressPage } from './pages/Progress'
import { Profile } from './pages/Profile'
import { SettingsPage } from './pages/Settings'
import { HelpPage } from './pages/Help'
import { Login } from './pages/Login'
import { Register } from './pages/Register'
import { ForgotPassword } from './pages/ForgotPassword'
import { ResetPassword } from './pages/ResetPassword'
import { VerifyEmail } from './pages/VerifyEmail'
import { OAuthCallback } from './pages/OAuthCallback'
import { Onboarding } from './pages/Onboarding'
import { AdminUsers } from './pages/AdminUsers'
import { AdminCourseRequests } from './pages/AdminCourseRequests'
import { useAuth } from './stores/authStore'
import { NovaGuide } from './components/NovaGuide'
import { BookOpen, ChevronLeft, Loader2 } from 'lucide-react'

function LearningPageLayout() {
  const location = useLocation()
  const topicRoute = location.pathname.match(/^\/courses\/([^/]+)\/topics\/([^/]+)(?:\/(learn|notes))?\/?$/)
  const courseId = topicRoute ? decodeURIComponent(topicRoute[1]) : null
  const topicId = topicRoute ? decodeURIComponent(topicRoute[2]) : null
  const isTopic = Boolean(topicRoute)
  const isLearnPage = topicRoute?.[3] === 'learn'

  return (
    <div className="sf-learning-shell">
      <div className="sf-learning-shell__inner">
        <header className="sf-learning-header">
          <NavLink to="/dashboard" className="sf-learning-brand" aria-label="Euno dashboard">
            <img src="/icons/euno-mark.svg" alt="" />
            <span>Euno</span>
          </NavLink>
          <nav className="sf-learning-nav" aria-label="Topic navigation">
            {isTopic && (
              <NavLink to={`/courses/${courseId}`} className="sf-learning-nav__link sf-learning-nav__link--back">
                <span className="sf-learning-nav__icon"><ChevronLeft size={16} aria-hidden="true" /></span>
                Back to course
              </NavLink>
            )}
            {isLearnPage && (
              <NavLink
                to={`/courses/${courseId}/topics/${topicId}/notes`}
                className="sf-learning-nav__link sf-learning-nav__link--notes"
              >
                <span className="sf-learning-nav__icon"><BookOpen size={16} aria-hidden="true" /></span>
                Open notes
              </NavLink>
            )}
          </nav>
        </header>
        <main id="main-content" className="sf-learning-shell__main" tabIndex={-1}>
          <Outlet />
        </main>
      </div>
      <NovaGuide />
    </div>
  )
}

// The app subdomain opens the workspace or its sign-in screen.
function HomeRoute() {
  const { isAuthenticated, isLoading } = useAuth()

  if (isLoading) {
    return (
      <div
        className="min-h-screen flex items-center justify-center"
        style={{ background: 'var(--sf-paper)', color: 'var(--sf-light-text)' }}
      >
        <Loader2 size={48} className="animate-spin" style={{ color: 'var(--sf-blue)' }} aria-hidden="true" />
      </div>
    )
  }

  return isAuthenticated
    ? <Navigate to="/dashboard" replace />
    : <Navigate to="/login" replace />
}

function AppRoutes() {
  return (
    <Routes>
      {/* App entry point */}
      <Route path="/" element={<HomeRoute />} />

      {/* Public routes */}
      <Route element={<PublicOnlyRoute />}>
        <Route path="/login" element={<Login />} />
        <Route path="/register" element={<Register />} />
      </Route>

      {/* OAuth provider redirect target; must sit outside the guest-only guard. */}
      <Route path="/auth/callback" element={<OAuthCallback />} />

      <Route element={<ProtectedRoute requireAuth={true} requireOnboarding={false} />}>
        <Route path="/onboarding" element={<Onboarding />} />
      </Route>

      {/* Auth links from email must work even while signed in */}
      <Route path="/forgot-password" element={<ForgotPassword />} />
      <Route path="/reset-password" element={<ResetPassword />} />
      <Route path="/verify-email" element={<VerifyEmail />} />

      {/* Protected routes */}
      <Route element={<ProtectedRoute requireAuth={true} />}>
        <Route element={<AppShell />}>
          <Route path="/dashboard" element={<Dashboard />} />
          <Route path="/courses" element={<Courses />} />
          <Route path="/courses/:courseId" element={<CourseDetail />} />
          <Route path="/notes" element={<Notes />} />
          <Route path="/past-questions" element={<PastQuestions />} />
          <Route path="/glossary" element={<Glossary />} />
          <Route path="/calendar" element={<Navigate to="/dashboard" replace />} />
          <Route path="/progress" element={<ProgressPage />} />
          <Route path="/profile" element={<Profile />} />
          <Route path="/settings" element={<SettingsPage />} />
          <Route path="/help" element={<HelpPage />} />
          <Route element={<ProtectedRoute requireAuth={true} requireAdmin={true} />}>
            <Route path="/admin/users" element={<AdminUsers />} />
            <Route path="/admin/course-requests" element={<AdminCourseRequests />} />
          </Route>
        </Route>

        <Route element={<LearningPageLayout />}>
          <Route path="/courses/:courseId/topics/:topicId" element={<Navigate to="learn" replace />} />
          <Route path="/courses/:courseId/topics/:topicId/learn" element={<Learn />} />
          <Route path="/courses/:courseId/topics/:topicId/notes" element={<Topic />} />
        </Route>

        <Route element={<ChatPageContainer />}>
          <Route path="/chat" element={<Chat />} />
        </Route>
      </Route>

      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  )
}

function App() {
  return (
    <AuthProvider>
      <AppRoutes />
    </AuthProvider>
  )
}

export default App