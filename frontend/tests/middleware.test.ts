import { describe, it, expect, vi, beforeEach } from 'vitest'
import { middleware } from '@/middleware'
import { NextRequest } from 'next/server'

function createRequest(
  path: string,
  options: {
    cookies?: Record<string, string>
    acceptLanguage?: string
  } = {}
): NextRequest {
  const url = `http://localhost:3000${path}`
  const headers = new Headers()
  if (options.acceptLanguage) {
    headers.set('accept-language', options.acceptLanguage)
  }

  const req = new NextRequest(url, { headers })

  if (options.cookies) {
    Object.entries(options.cookies).forEach(([key, value]) => {
      req.cookies.set(key, value)
    })
  }

  return req
}

describe('middleware', () => {
  beforeEach(() => {
    vi.clearAllMocks()
  })

  describe('route protection', () => {
    it('leaves the app legal document language to its URL without setting cookies', () => {
      const response = middleware(
        createRequest('/app/legal/es/privacy', { acceptLanguage: 'de' })
      )
      expect(response.status).toBe(200)
      expect(response.headers.has('location')).toBe(false)
      expect(response.headers.has('set-cookie')).toBe(false)
      expect(response.headers.has('x-middleware-request-x-next-locale')).toBe(false)
    })

    it.each([
      '/.well-known/apple-app-site-association',
      '/.well-known/assetlinks.json',
    ])('serves %s without authentication or locale cookies', (path) => {
      const response = middleware(createRequest(path))
      expect(response.status).toBe(200)
      expect(response.headers.has('location')).toBe(false)
      expect(response.headers.has('set-cookie')).toBe(false)
      expect(response.headers.has('x-middleware-request-x-next-locale')).toBe(false)
    })

    const protectedPaths = [
      '/dashboard',
      '/games',
      '/help/review',
      '/reading',
      '/settings/review',
      '/situations',
    ]

    it.each(protectedPaths)(
      'redirects %s to /login without refresh_token',
      (path) => {
        const req = createRequest(path)
        const res = middleware(req)

        expect(res.status).toBe(307)
        expect(res.headers.get('location')).toContain('/login')
      }
    )

    it.each(protectedPaths)('allows %s with refresh_token', (path) => {
      const req = createRequest(path, {
        cookies: { refresh_token: 'valid-token' },
      })
      const res = middleware(req)

      expect(res.status).toBe(200)
    })

    it('allows public routes without refresh_token', () => {
      const req = createRequest('/login')
      const res = middleware(req)

      expect(res.status).toBe(200)
    })

    it('lets unknown paths with a similar name reach the not-found page', () => {
      expect(
        middleware(createRequest('/help/reviews')).headers.get('location')
      ).toBeNull()
    })

    it('redirects for nested protected routes', () => {
      const req = createRequest('/admin/users')
      const res = middleware(req)

      expect(res.status).toBe(307)
      expect(res.headers.get('location')).toContain('/login')
    })

    it('redirects for lesson routes', () => {
      const req = createRequest('/lesson/123')
      const res = middleware(req)

      expect(res.status).toBe(307)
    })
  })

  it.each([
    ['/settings/account?token=private&plan=monthly', '/login?from=account'],
    ['/settings/account/other?from=account', '/login'],
    ['/dashboard?from=account', '/login'],
  ])(
    'sets the login destination for %s without forwarding its query',
    (path, target) => {
      const res = middleware(createRequest(path))
      expect(res.status).toBe(307)
      expect(res.headers.get('location')).toBe(`http://localhost:3000${target}`)
    }
  )

  describe('locale detection', () => {
    it.each([
      ['cs-CZ,fr-CA;q=0.8', 'cs'],
      ['fr-CA;q=0.8,cs-CZ;q=0.8', 'fr'],
      ['cs-CZ;q=0.6,fr-CA;q=0.9', 'fr'],
      ['cs-CZ;q=0', 'en'],
      ['ja-JP,fr-CA;q=0.8', 'ja'],
      ['ja-JP;q=0.6,fr-CA;q=0.9', 'fr'],
      ['ja-JP;q=0', 'en'],
      ['ko-KR,fr-CA;q=0.8', 'ko'],
      ['ko-KR;q=0.6,fr-CA;q=0.9', 'fr'],
      ['ko-KR;q=0', 'en'],
      ['ko-KP,fr', 'ko'],
      ['zh-Hans-CN,fr-CA;q=0.8', 'zh-Hans'],
      ['zh-Hant-CN,zh,es-MX;q=0.6', 'zh-Hant'],
      ['zh-Hans-TW,zh-HK', 'zh-Hans'],
      ['zh-SG,zh-HK,zh-MO', 'zh-Hans'],
      ['zh-Hant,zh-HK,zh-MO,zh', 'zh-Hant'],
      ['zh-TW,it;q=0,es;q=0.4,de;q=0.9', 'zh-Hant'],
      ['zh-TW;q=0,it;q=0,es;q=0.4,de;q=0.9', 'de'],
      ['zh', 'en'],
      ['zh,zh-Latn-TW,es-MX;q=0.6', 'es'],
    ])(
      'forwards and persists the available locale for %s',
      (header, expected) => {
        const res = middleware(
          createRequest('/login', { acceptLanguage: header })
        )
        expect(res.headers.get('x-middleware-request-x-next-locale')).toBe(
          expected
        )
        expect(res.cookies.get('NEXT_LOCALE')?.value).toBe(expected)
      }
    )

    it.each(['en', 'zh-Hant', 'ja', 'ko', 'cs'])(
      'forwards an explicit %s cookie ahead of browser preferences',
      (locale) => {
        const req = createRequest('/login', {
          cookies: { NEXT_LOCALE: locale },
          acceptLanguage: 'zh-CN,fr',
        })
        expect(
          middleware(req).headers.get('x-middleware-request-x-next-locale')
        ).toBe(locale)
      }
    )

    it.each(['ja-JP', 'ko-KR', 'KO', 'cs-CZ', 'CS'])(
      'ignores the noncanonical UI cookie %s',
      (locale) => {
        const req = createRequest('/login', {
          cookies: { NEXT_LOCALE: locale },
          acceptLanguage: 'fr-CA',
        })
        expect(
          middleware(req).headers.get('x-middleware-request-x-next-locale')
        ).toBe('fr')
      }
    )

    it('respects NEXT_LOCALE cookie and sets it in response', () => {
      const req = createRequest('/login', {
        cookies: { NEXT_LOCALE: 'es' },
        acceptLanguage: 'fr',
      })
      const res = middleware(req)

      const setCookie = res.headers.get('set-cookie')
      expect(setCookie).toBeNull()
    })

    it('detects locale from Accept-Language header and sets cookie', () => {
      const req = createRequest('/login', {
        acceptLanguage: 'es-ES,es;q=0.9,en;q=0.8',
      })
      const res = middleware(req)

      const setCookie = res.headers.get('set-cookie')
      expect(setCookie).toContain('NEXT_LOCALE=es')
    })

    it('detects Swedish browser language from sv-SE', () => {
      const req = createRequest('/login', {
        acceptLanguage: 'sv-SE,sv;q=0.9,en;q=0.8',
      })

      const res = middleware(req)
      expect(res.headers.get('set-cookie')).toContain('NEXT_LOCALE=sv')
    })

    it('detects Danish browser language from da-DK', () => {
      const req = createRequest('/login', {
        acceptLanguage: 'da-DK,da;q=0.9,en;q=0.8',
      })

      const res = middleware(req)
      expect(res.headers.get('set-cookie')).toContain('NEXT_LOCALE=da')
    })

    it('detects Finnish browser language from fi-FI', () => {
      const req = createRequest('/login', {
        acceptLanguage: 'fi-FI,fi;q=0.9,en;q=0.8',
      })

      const res = middleware(req)
      expect(res.headers.get('set-cookie')).toContain('NEXT_LOCALE=fi')
    })

    it('detects Croatian browser language from hr-HR', () => {
      const req = createRequest('/login', {
        acceptLanguage: 'hr-HR,hr;q=0.9,en;q=0.8',
      })

      const res = middleware(req)
      expect(res.headers.get('set-cookie')).toContain('NEXT_LOCALE=hr')
    })

    it('falls back to en when no locale detected', () => {
      const req = createRequest('/login')
      const res = middleware(req)

      const setCookie = res.headers.get('set-cookie')
      expect(setCookie).toContain('NEXT_LOCALE=en')
    })

    it('parses complex Accept-Language headers', () => {
      const req = createRequest('/login', {
        acceptLanguage: 'fr-FR,fr;q=0.9,en-US;q=0.8,en;q=0.7',
      })
      const res = middleware(req)

      const setCookie = res.headers.get('set-cookie')
      expect(setCookie).toContain('NEXT_LOCALE=fr')
    })

    it('sets NEXT_LOCALE cookie when not present', () => {
      const req = createRequest('/login', {
        acceptLanguage: 'es',
      })
      const res = middleware(req)

      const setCookie = res.headers.get('set-cookie')
      expect(setCookie).toContain('NEXT_LOCALE=es')
    })

    it('does not overwrite existing NEXT_LOCALE cookie', () => {
      const req = createRequest('/login', {
        cookies: { NEXT_LOCALE: 'fr' },
        acceptLanguage: 'es',
      })
      const res = middleware(req)

      const setCookie = res.headers.get('set-cookie')
      expect(setCookie).toBeNull()
    })

    it('sets locale cookie on redirect to /login', () => {
      const req = createRequest('/dashboard', {
        acceptLanguage: 'es',
      })
      const res = middleware(req)

      const setCookie = res.headers.get('set-cookie')
      expect(setCookie).toContain('NEXT_LOCALE=es')
    })
  })
})
