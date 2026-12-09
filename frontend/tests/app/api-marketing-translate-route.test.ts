import { afterEach, expect, it, vi } from 'vitest'
import { POST } from '@/app/api/admin/marketing/translate/route'

afterEach(() => {
  vi.unstubAllGlobals()
})

it('forwards the admin request and preserves upstream throttling', async () => {
  const upstream = vi.fn().mockResolvedValue(
    Response.json({ detail: 'Too many requests' }, {
      status: 429,
      headers: { 'Retry-After': '60' },
    })
  )
  vi.stubGlobal('fetch', upstream)
  const body = JSON.stringify({ source_locale: 'es', subject: 'Oferta', body: 'Hola' })
  const response = await POST(new Request('https://example.test/api/admin/marketing/translate', {
    method: 'POST',
    body,
    headers: {
      Authorization: 'Bearer test',
      'Content-Type': 'application/json',
      'X-Real-IP': '192.0.2.1',
    },
  }))

  const [url, options] = upstream.mock.calls[0]
  expect(url).toMatch(/\/api\/admin\/marketing\/translate$/)
  expect(options.body).toBe(body)
  expect(options.headers.get('Authorization')).toBe('Bearer test')
  expect(options.headers.get('X-Real-IP')).toBe('192.0.2.1')
  expect(response.status).toBe(429)
  expect(response.headers.get('Retry-After')).toBe('60')
  expect(await response.json()).toEqual({ detail: 'Too many requests' })
})
