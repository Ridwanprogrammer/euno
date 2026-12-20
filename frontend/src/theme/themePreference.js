import { useSyncExternalStore } from 'react'

const STORAGE_KEY = 'sf-theme'
const THEME_CHANGE_EVENT = 'euno-theme-change'

function getTheme() {
  return 'light'
}

function subscribe(onChange) {
  window.addEventListener(THEME_CHANGE_EVENT, onChange)
  return () => window.removeEventListener(THEME_CHANGE_EVENT, onChange)
}

export function useThemePreference() {
  return useSyncExternalStore(subscribe, getTheme, () => 'light')
}

export function setThemePreference(_theme) {
  localStorage.setItem(STORAGE_KEY, 'light')
  document.documentElement.dataset.theme = 'light'
  window.dispatchEvent(new Event(THEME_CHANGE_EVENT))
}

export function initializeThemePreference() {
  localStorage.setItem(STORAGE_KEY, 'light')
  document.documentElement.dataset.theme = 'light'
}
