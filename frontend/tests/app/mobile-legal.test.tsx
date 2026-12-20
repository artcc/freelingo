import { NextIntlClientProvider } from 'next-intl'
import { renderToStaticMarkup } from 'react-dom/server'
import { describe, expect, it, vi } from 'vitest'
import PrivacyPage from '@/app/(legal)/privacy/page'
import TermsPage from '@/app/(legal)/terms/page'
import {
  generateStaticParams,
  GET,
} from '@/app/app/legal/[locale]/[document]/route'
import { loadCatalog } from '@/i18n/catalog'
import { SUPPORTED_LOCALES } from '@/lib/locales'

// Docker mounts/copies these same root catalogs into frontend/messages.
vi.mock('@/i18n/catalog', () => ({
  loadCatalog: async (locale: string) =>
    (await import(`../../../messages/${locale}.json`)).default,
}))

function request(locale: string, document: string) {
  return GET(new Request(`https://example.invalid/app/legal/${locale}/${document}`), {
    params: Promise.resolve({ locale, document }),
  })
}

function content(root: Element) {
  return Array.from(root.querySelectorAll('h1, h2, p, li'), (node) => [
    node.tagName,
    // The website adds a decorative dash before each list item.
    (node.querySelector('span:last-child') ?? node).textContent,
  ])
}

describe('mobile legal documents', () => {
  const paths = generateStaticParams()

  it('generates both documents for every supported interface language', () => {
    expect(paths).toHaveLength(SUPPORTED_LOCALES.length * 2)
    for (const locale of SUPPORTED_LOCALES) {
      expect(paths).toContainEqual({ locale, document: 'terms' })
      expect(paths).toContainEqual({ locale, document: 'privacy' })
    }
  })

  it.each(paths)('preserves the web text for $locale/$document', async ({
    locale,
    document,
  }) => {
    const response = await request(locale, document)
    expect(response.status).toBe(200)
    expect(response.headers.get('content-type')).toBe('text/html; charset=utf-8')
    expect(response.headers.get('content-language')).toBe(locale)
    expect(response.headers.has('set-cookie')).toBe(false)
    const parser = new DOMParser()
    const app = parser.parseFromString(await response.text(), 'text/html')
    expect(app.documentElement.lang).toBe(locale)
    expect(app.querySelector('meta[name=robots]')?.getAttribute('content')).toContain('noindex')
    expect(app.querySelector('a, nav, script, form, button, iframe')).toBeNull()
    const messages = await loadCatalog(locale)
    if (document === 'privacy') {
      const profile = messages.legal.privacy.s4Profile
      expect(app.querySelector('section:nth-of-type(4)')?.textContent).toContain(profile)
      const section = Array.from(app.querySelectorAll('section')).find((node) =>
        node.querySelector('h2')?.textContent?.includes('iPadOS')
      )
      expect(section?.textContent).not.toContain(profile)
      for (const service of [
        'OpenAI',
        'Firebase Analytics',
        'Crashlytics',
        'Remote Config',
        'App Store',
        'RevenueCat',
      ]) {
        expect(section?.textContent).toContain(service)
      }
    }

    const Page = document === 'terms' ? TermsPage : PrivacyPage
    const html = renderToStaticMarkup(
      <NextIntlClientProvider locale={locale} messages={messages} timeZone="UTC">
        <Page />
      </NextIntlClientProvider>
    )
    const web = parser.parseFromString(html, 'text/html')
    const article = web.querySelector('h1')!.parentElement!.parentElement!
    expect(content(app.querySelector('main')!)).toEqual(content(article))
  })

  it('rejects unknown languages and documents', async () => {
    expect((await request('unknown', 'terms')).status).toBe(404)
    expect((await request('en', 'login')).status).toBe(404)
  })
})
