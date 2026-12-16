import { loadCatalog } from '@/i18n/catalog'
import { isSupportedLocale, SUPPORTED_LOCALES } from '@/lib/locales'
import { renderDocument } from '../../document'

export const dynamic = 'force-static'
export const dynamicParams = false

export function generateStaticParams() {
  return SUPPORTED_LOCALES.flatMap((locale) => [
    { locale, document: 'terms' },
    { locale, document: 'privacy' },
  ])
}

export async function GET(
  _request: Request,
  { params }: { params: Promise<{ locale: string; document: string }> }
) {
  const { locale, document } = await params
  if (
    !isSupportedLocale(locale) ||
    (document !== 'terms' && document !== 'privacy')
  ) {
    return new Response(null, { status: 404 })
  }

  const { legal } = await loadCatalog(locale)
  return new Response(renderDocument(locale, document, legal[document]), {
    headers: {
      'Content-Type': 'text/html; charset=utf-8',
      'Content-Language': locale,
      'X-Robots-Tag': 'noindex, nofollow',
    },
  })
}
