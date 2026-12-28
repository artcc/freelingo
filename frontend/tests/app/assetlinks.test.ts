import { expect, it } from 'vitest'
import { GET } from '@/app/.well-known/assetlinks.json/route'

const debugHost = 'freelingo.homelab.arturocarreterocalvo.com'

function getAssetLinks(host?: string) {
  const headers = new Headers({ 'x-forwarded-host': debugHost })
  if (host) headers.set('host', host)
  const url = 'https://localhost/.well-known/assetlinks.json'
  return GET(new Request(url, { headers }))
}

it.each([debugHost, `${debugHost.toUpperCase()}:443`])(
  'associates App Links and shared credentials with the debug signer on %s',
  async (host) => {
    const response = getAssetLinks(host)
    expect(response.status).toBe(200)
    expect(response.headers.get('content-type')).toBe('application/json')
    expect(response.headers.get('cache-control')).toBe('no-store')
    expect(await response.json()).toEqual([
      {
        relation: [
          'delegate_permission/common.handle_all_urls',
          'delegate_permission/common.get_login_creds',
        ],
        target: {
          namespace: 'android_app',
          package_name: 'com.artcc.freelingo.android',
          sha256_cert_fingerprints: [
            '26:3F:6F:CB:23:A2:89:D6:86:DA:32:AC:D7:48:B6:E6:42:D2:5D:AD:8D:78:C6:C3:DD:B7:17:63:01:A3:3D:D1',
          ],
        },
      },
    ])
  }
)

it.each([
  'freelingo.app',
  'freelingo.app:443',
  `${debugHost}:8443`,
  `${debugHost}.example.org`,
  undefined,
])('ignores a forwarded debug host for Host: %s', async (host) => {
  const response = getAssetLinks(host)
  expect(response.status).toBe(200)
  expect(response.headers.get('content-type')).toBe('application/json')
  expect(await response.json()).toEqual([])
})
