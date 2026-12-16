export const dynamic = 'force-static'

export function GET() {
  return Response.json({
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
  })
}
