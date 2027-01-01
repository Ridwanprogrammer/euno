// Euno Configuration
// Update these values for your institution

// Institution is now generic — the app is for university students worldwide,
// not limited to any specific university or level. Students can add their
// university from the Profile page.
export const APP_CONFIG = {
  // Institution branding — kept generic; students set their own university
  // from /profile.  The old FUGUS‑specific fields have been removed.
  institution: {
    name: 'University',
    // shortName, level, semester, program removed — not hard‑coded any more,
    // so the app does not declare itself as “only for FUGUS 200L” students.
  },

  // App metadata
  app: {
    name: 'Euno',
    tagline: 'Your learning workspace',
    description: 'Adaptive learning, progress tracking, and AI-assisted study recommendations',
  },

  // Feature flags
  features: {
    aiChat: true,
    glossary: true,
    progressTracking: true,
    courseEnrollment: true,
  },

  // UI preferences
  ui: {
    defaultTheme: 'light',
    animationsEnabled: true,
    compactMode: false,
  },
}

export const getInstitutionLabel = () => {
  // No longer hard‑codes shortName/level; falls back to “University”.
  return 'University'
}

export const getFullInstitutionLabel = () => {
  // Falls back to a simple generic label.
  return 'University'
}