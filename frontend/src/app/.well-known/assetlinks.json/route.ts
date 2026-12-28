const debugHost = 'freelingo.homelab.arturocarreterocalvo.com'
const debugFingerprint =
  '26:3F:6F:CB:23:A2:89:D6:86:DA:32:AC:D7:48:B6:E6:42:D2:5D:AD:8D:78:C6:C3:DD:B7:17:63:01:A3:3D:D1'

export function GET(request: Request) {
  const host = request.headers.get('host')?.toLowerCase()
  const headers = { 'Cache-Control': 'no-store' }

  if (host !== debugHost && host !== `${debugHost}:443`) {
    return Response.json([], { headers })
  }

  return Response.json(
    [
      {
        relation: [
          'delegate_permission/common.handle_all_urls',
          'delegate_permission/common.get_login_creds',
        ],
        target: {
          namespace: 'android_app',
          package_name: 'com.artcc.freelingo.android',
          sha256_cert_fingerprints: [debugFingerprint],
        },
      },
    ],
    { headers }
  )
}
