export const dynamic = 'force-static'

export function GET() {
  return Response.json({
    applinks: {
      details: [
        {
          appIDs: ['Q4X55987WE.com.artcc.freelingo-ios'],
          components: [{ '/': '/reset-password', '?': { token: '?*' } }],
        },
      ],
    },
  })
}
