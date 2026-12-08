// Single source of truth for supported locales.
// This file must remain a pure ES module (no Node.js APIs) so it can be
// imported from both the Edge-runtime middleware and server-side code.

export const SUPPORTED_LOCALES = [
  'en',
  'es',
  'fr',
  'pt',
  'de',
  'it',
  'pl',
  'nl',
  'ro',
  'ru',
  'tr',
  'sv',
  'da',
  'fi',
  'hr',
  'zh-Hans',
  'zh-Hant',
  'ja',
  'ko',
  'cs',
] as const

// Account preferences have separate contracts, even when their inventories coincide.
export const NATIVE_LANGUAGES = [
  'en',
  'es',
  'fr',
  'pt',
  'de',
  'it',
  'pl',
  'nl',
  'ro',
  'ru',
  'tr',
  'sv',
  'da',
  'fi',
  'hr',
  'zh-Hans',
  'zh-Hant',
  'ja',
  'ko',
  'cs',
] as const

export type Locale = (typeof SUPPORTED_LOCALES)[number]

export function isSupportedLocale(value: string | undefined): value is Locale {
  return SUPPORTED_LOCALES.some((locale) => locale === value)
}

export function localeFromLanguageTag(tag: string): string | undefined {
  const normalized = tag.trim().replaceAll('_', '-')
  const language = normalized.split('-', 1)[0].toLowerCase()
  if (language !== 'zh') return language

  try {
    const { script, region } = new Intl.Locale(normalized)
    if (script) {
      if (script === 'Hans' || script === 'Hant') return `zh-${script}`
      return undefined
    }
    if (region === 'CN' || region === 'SG') return 'zh-Hans'
    if (region === 'TW' || region === 'HK' || region === 'MO') return 'zh-Hant'
  } catch {
    // An invalid language range must not discard subsequent preferences.
  }
  return undefined
}

export function preferredLocale(tags: readonly string[]): Locale | undefined {
  for (const tag of tags) {
    const locale = localeFromLanguageTag(tag)
    if (isSupportedLocale(locale)) return locale
  }
  return undefined
}
