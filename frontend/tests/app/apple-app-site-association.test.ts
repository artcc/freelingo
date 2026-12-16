import { expect, it } from 'vitest'
import { GET } from '@/app/.well-known/apple-app-site-association/route'

it('associates Universal Links and shared web credentials with Lingu', async () => {
  const response = GET()

  expect(response.status).toBe(200)
  expect(response.headers.get('content-type')).toBe('application/json')
  expect(await response.json()).toEqual({
    applinks: {
      details: [
        {
          appIDs: ['Q4X55987WE.com.artcc.freelingo-ios'],
          components: [
            { '/': '/dashboard' },
            { '/': '/reset-password', '?': { token: '?*' } },
            { '/': '/settings/account', '#': 'privacy' },
            { '/': '/verify-email', '?': { token: '?*' } },
          ],
        },
      ],
    },
    webcredentials: { apps: ['Q4X55987WE.com.artcc.freelingo-ios'] },
  })
})
