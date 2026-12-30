import { apiFetch } from '@/lib/api'

export type ExportError =
  'invalidPassword' | 'inProgress' | 'rateLimited' | 'failed'

type ExportResult =
  { error: ExportError; retryAfter?: number } | { blob: Blob; filename: string }

const disposition =
  /^attachment;\s*filename="(freelingo-export-\d{8}T\d{6}Z\.zip)"$/

function retryDelay(value: string | null) {
  if (!value) return 0
  const delay = /^\d+$/.test(value)
    ? Number(value) * 1000
    : Date.parse(value) - Date.now()
  return Number.isFinite(delay) ? Math.max(0, delay) : 0
}

export async function requestDataExport(
  password: string,
  signal: AbortSignal
): Promise<ExportResult> {
  const response = await apiFetch('/api/auth/me/export', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ current_password: password }),
    signal,
    cache: 'no-store',
    redirect: 'error',
  })
  signal.throwIfAborted()
  if (response.status === 429) {
    return {
      error: 'rateLimited',
      retryAfter: retryDelay(response.headers.get('Retry-After')),
    }
  }
  if (response.status === 403 || response.status === 409) {
    const body = await response.json()
    if (response.status === 403 && body?.detail === 'invalid_current_password')
      return { error: 'invalidPassword' }
    if (response.status === 409 && body?.detail === 'export_in_progress')
      return { error: 'inProgress' }
    return { error: 'failed' }
  }

  const filename = response.headers
    .get('Content-Disposition')
    ?.match(disposition)?.[1]
  const length = response.headers.get('Content-Length')
  if (
    response.status !== 200 ||
    response.headers.get('Content-Type') !== 'application/zip' ||
    !filename ||
    !length ||
    !/^\d+$/.test(length)
  ) {
    return { error: 'failed' }
  }
  const blob = await response.blob()
  signal.throwIfAborted()
  // The backend writes a nonempty ZIP without an archive comment. Check both
  // signatures without copying the entire archive into JavaScript memory.
  if (
    blob.size !== Number(length) ||
    (await blob.slice(0, 4).text()) !== 'PK\x03\x04' ||
    (await blob.slice(-22, -18).text()) !== 'PK\x05\x06'
  ) {
    return { error: 'failed' }
  }
  return { blob, filename }
}

export function downloadArchive(blob: Blob, filename: string) {
  const link = document.createElement('a')
  const url = URL.createObjectURL(blob)
  try {
    link.href = url
    link.download = filename
    link.hidden = true
    document.body.append(link)
    link.click()
  } finally {
    link.remove()
    // Let the browser start consuming the URL before releasing it.
    setTimeout(() => URL.revokeObjectURL(url), 0)
  }
}
