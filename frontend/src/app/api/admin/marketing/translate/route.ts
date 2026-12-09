const BACKEND_URL = process.env.BACKEND_URL || 'http://backend:8000'

// The ordinary API rewrite stops at 30s. The backend translation budget is 240s.
export async function POST(request: Request): Promise<Response> {
  const deadline = AbortSignal.timeout(250_000)
  const headers = new Headers()
  for (const name of [
    'Authorization',
    'Content-Type',
    'X-Real-IP',
    'X-Forwarded-For',
  ]) {
    const value = request.headers.get(name)
    if (value) headers.set(name, value)
  }
  try {
    const upstream = await fetch(
      `${BACKEND_URL}/api/admin/marketing/translate`,
      {
        method: 'POST',
        headers,
        body: await request.text(),
        signal: AbortSignal.any([request.signal, deadline]),
      }
    )
    const responseHeaders = new Headers({ 'Cache-Control': 'no-store' })
    for (const name of ['Content-Type', 'Retry-After']) {
      const value = upstream.headers.get(name)
      if (value) responseHeaders.set(name, value)
    }
    return new Response(await upstream.text(), {
      status: upstream.status,
      headers: responseHeaders,
    })
  } catch (error) {
    if (deadline.aborted && !request.signal.aborted) {
      return Response.json({ detail: 'Translation timed out' }, { status: 504 })
    }
    throw error
  }
}
