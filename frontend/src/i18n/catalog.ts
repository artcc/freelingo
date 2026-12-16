import type { Locale } from '@/lib/locales'

export async function loadCatalog(locale: Locale) {
  return (await import(`../../messages/${locale}.json`)).default
}
