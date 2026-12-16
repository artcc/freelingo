export const dynamic = 'force-static'

const appID = 'Q4X55987WE.com.artcc.freelingo-ios'

export function GET() {
  return Response.json({
    applinks: {
      details: [
        {
          appIDs: [appID],
          components: [
            { '/': '/dashboard' },
            { '/': '/reset-password', '?': { token: '?*' } },
            { '/': '/settings/account', '#': 'privacy' },
            { '/': '/verify-email', '?': { token: '?*' } },
          ],
        },
      ],
    },
    webcredentials: { apps: [appID] },
  })
}
