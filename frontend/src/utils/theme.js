/** Theme preference: follow OS by default, persist explicit user choice. */
const STORAGE_KEY = 'tu-theme'

function systemTheme() {
  return window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light'
}

export function getPreferredTheme() {
  const stored = localStorage.getItem(STORAGE_KEY)
  if (stored === 'dark' || stored === 'light') return stored
  return systemTheme()
}

export function applyTheme(theme) {
  const dark = theme === 'dark'
  document.documentElement.classList.toggle('app-dark', dark)
  document.documentElement.style.colorScheme = dark ? 'dark' : 'light'
}

export function initTheme() {
  applyTheme(getPreferredTheme())

  const media = window.matchMedia('(prefers-color-scheme: dark)')
  const onChange = (event) => {
    if (!localStorage.getItem(STORAGE_KEY)) {
      applyTheme(event.matches ? 'dark' : 'light')
    }
  }

  if (media.addEventListener) media.addEventListener('change', onChange)
  else media.addListener(onChange)
}

export function toggleTheme() {
  const next = document.documentElement.classList.contains('app-dark') ? 'light' : 'dark'
  localStorage.setItem(STORAGE_KEY, next)
  applyTheme(next)
  return next
}

export function currentTheme() {
  return document.documentElement.classList.contains('app-dark') ? 'dark' : 'light'
}

export function hasStoredTheme() {
  const stored = localStorage.getItem(STORAGE_KEY)
  return stored === 'dark' || stored === 'light'
}
