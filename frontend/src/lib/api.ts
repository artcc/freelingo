import { loginHrefForPage } from '@/lib/login-navigation'
import { useAuthStore } from '@/store/auth'
import { useLoadingStore } from '@/store/loading'

const BASE_URL = ''

let refreshRequest: {
  sessionVersion: number
  promise: Promise<string | null>
} | null = null
let accessTokenRequest: {
  sessionVersion: number
  promise: Promise<string>
} | null = null

function currentSession(sessionVersion: number, expectedUserId?: number) {
  const state = useAuthStore.getState()
  if (
    state.sessionVersion !== sessionVersion ||
    (expectedUserId !== undefined && state.user?.id !== expectedUserId)
  ) {
    throw new DOMException('Authentication session changed', 'AbortError')
  }
  return state
}

// Scheduling hint only. Opaque tokens and unrecognised claims still go to the server.
export function accessTokenExpiresSoon(token: string): boolean {
  const parts = token.split('.')
  if (parts.length !== 3) return false
  try {
    const payload = atob(parts[1].replace(/-/g, '+').replace(/_/g, '/'))
    const exp = JSON.parse(payload)?.exp
    return Number.isFinite(exp) && exp * 1000 <= Date.now() + 10_000
  } catch {
    return false
  }
}

// Share the HTTP rotation between session restoration and API recovery. Consumers
// own ordinary state changes. A cross-tab account conflict invalidates this session.
export function requestAccessToken(signal?: AbortSignal): Promise<string> {
  signal?.throwIfAborted()
  const { sessionVersion, accessToken, user } = useAuthStore.getState()
  if (accessTokenRequest?.sessionVersion === sessionVersion) {
    return waitForToken(accessTokenRequest.promise, signal)
  }
  const promise = (async () => {
    const headers: Record<string, string> = {}
    if (accessToken) headers.Authorization = `Bearer ${accessToken}`
    if (user) headers['X-Expected-User-ID'] = String(user.id)
    const res = await fetch(`${BASE_URL}/api/auth/refresh`, {
      method: 'POST',
      credentials: 'include',
      ...(Object.keys(headers).length ? { headers } : {}),
    })
    if (res.status === 409) {
      const state = currentSession(sessionVersion, user?.id)
      // Clear only local state, not the shared cookie belonging to the other tab.
      state.logout()
      // eslint-disable-next-line @next/next/no-location-assign-relative-destination -- Full reload discards stale session state.
      if (typeof window !== 'undefined') window.location.assign('/login')
      throw new DOMException('Authentication account changed', 'AbortError')
    }
    if (!res.ok) throw new Error('refresh failed')
    const { access_token } = await res.json()
    currentSession(sessionVersion, user?.id)
    if (typeof access_token !== 'string' || !access_token) {
      throw new Error('refresh failed')
    }
    return access_token
  })().finally(() => {
    if (accessTokenRequest?.promise === promise) accessTokenRequest = null
  })
  accessTokenRequest = { sessionVersion, promise }
  return waitForToken(promise, signal)
}

// Restore without logging out on failure; public/checkout pages own their error UI.
export async function restoreAccessToken(
  signal?: AbortSignal
): Promise<string> {
  signal?.throwIfAborted()
  const { sessionVersion, accessToken } = useAuthStore.getState()
  if (accessToken) return accessToken
  const token = await requestAccessToken()
  signal?.throwIfAborted()
  const state = currentSession(sessionVersion)
  if (state.accessToken) return state.accessToken
  state.setTokens(token)
  return token
}

async function refreshToken(sessionVersion: number): Promise<string | null> {
  const { accessToken, user } = currentSession(sessionVersion)
  if (refreshRequest?.sessionVersion === sessionVersion) {
    return refreshRequest.promise
  }
  const promise = (async () => {
    try {
      const access_token = await requestAccessToken()
      const state = currentSession(sessionVersion, user?.id)
      if (state.accessToken !== accessToken) return state.accessToken
      state.setTokens(access_token)
      return access_token
    } catch (error) {
      if (error instanceof DOMException && error.name === 'AbortError')
        throw error
      const state = currentSession(sessionVersion, user?.id)
      if (state.accessToken !== accessToken) return state.accessToken
      state.logout()
      if (typeof window !== 'undefined') {
        window.location.assign(
          loginHrefForPage(window.location.pathname, window.location.hash)
        )
      }
      return null
    }
  })().finally(() => {
    if (refreshRequest?.promise === promise) refreshRequest = null
  })
  refreshRequest = { sessionVersion, promise }
  return promise
}

export async function apiFetch(
  url: string,
  options: RequestInit = {}
): Promise<Response> {
  const { inc, dec } = useLoadingStore.getState()
  inc()
  try {
    return await _apiFetch(url, options)
  } finally {
    dec()
  }
}

async function _apiFetch(
  url: string,
  options: RequestInit = {}
): Promise<Response> {
  const { accessToken: token, sessionVersion } = useAuthStore.getState()
  const headers: Record<string, string> = {
    ...(options.headers as Record<string, string>),
  }
  if (token) {
    headers['Authorization'] = `Bearer ${token}`
  }

  let res = await fetch(`${BASE_URL}${url}`, {
    ...options,
    headers,
    credentials: 'include',
  })

  if (res.status === 401 && token) {
    const state = currentSession(sessionVersion)
    // A sibling may already have rotated this session while this response was pending.
    const newToken =
      state.accessToken !== token
        ? state.accessToken
        : await waitForRefresh(sessionVersion, options.signal)
    options.signal?.throwIfAborted()
    if (newToken) {
      currentSession(sessionVersion)
      headers['Authorization'] = `Bearer ${newToken}`
      res = await fetch(`${BASE_URL}${url}`, {
        ...options,
        headers,
        credentials: 'include',
      })
    }
  }

  return res
}

function waitForRefresh(
  sessionVersion: number,
  signal?: AbortSignal | null
): Promise<string | null> {
  signal?.throwIfAborted()
  return waitForToken(refreshToken(sessionVersion), signal)
}

function waitForToken<T>(
  pending: Promise<T>,
  signal?: AbortSignal | null
): Promise<T> {
  if (!signal) return pending
  // Cancel this consumer's wait, not the token rotation shared by other requests.
  return new Promise((resolve, reject) => {
    const abort = () => reject(signal.reason)
    signal.addEventListener('abort', abort, { once: true })
    pending.then(
      (token) => {
        signal.removeEventListener('abort', abort)
        resolve(token)
      },
      (error) => {
        signal.removeEventListener('abort', abort)
        reject(error)
      }
    )
  })
}

export function apiUrl(path: string): string {
  return `${BASE_URL}${path}`
}
