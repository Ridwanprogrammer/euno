const appUrl = (import.meta.env.VITE_APP_URL || 'https://app.euno.software').replace(/\/+$/, '')

export const APP_REGISTER_URL = `${appUrl}/register`
export const APP_LOGIN_URL = `${appUrl}/login`

