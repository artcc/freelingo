import { isSupportedLocale, preferredLocale } from '@/lib/locales'

function detectBrowserLocale() {
  const cookies = document.cookie
  if (/(?:^|;\s*)LOCALE_DETECTED=/.test(cookies)) return

  const localeCookie = /(?:^|;\s*)NEXT_LOCALE=([^;]*)/
  const current = cookies.match(localeCookie)?.[1]
  const attributes = 'path=/;max-age=31536000;SameSite=Lax'
  document.cookie = `LOCALE_DETECTED=1;${attributes}`
  if (isSupportedLocale(current)) return

  const languages = navigator.languages?.length
    ? navigator.languages
    : [navigator.language]
  const locale = preferredLocale(languages)
  if (!locale) return

  document.cookie = `NEXT_LOCALE=${locale};${attributes}`
  if (
    document.documentElement.lang !== locale &&
    document.cookie.match(localeCookie)?.[1] === locale
  ) {
    location.reload()
  }
}

// Cookie access can be disabled in sandboxed documents; retain the server locale.
try {
  detectBrowserLocale()
} catch (error) {
  if (!(error instanceof DOMException && error.name === 'SecurityError')) {
    throw error
  }
}
