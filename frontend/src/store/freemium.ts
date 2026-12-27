import { create } from 'zustand'
import { apiFetch } from '@/lib/api'
import { mapUser } from '@/lib/mappers'
import { useAuthStore } from '@/store/auth'

interface FreemiumStatus {
  trial_active: boolean
  trial_ends_at: string | null
  chat_remaining: number
  chat_limit: number
  lessons_remaining: number
  lessons_limit: number
  listening_remaining: number
  listening_limit: number
  reading_remaining: number
  reading_limit: number
  games_remaining: number
  games_limit: number
  grammar_practice_remaining?: number
  grammar_practice_limit?: number
  situations_remaining?: number
  situations_limit?: number
  voice_remaining_seconds: number
  voice_limit_seconds: number
}

interface FreemiumStore {
  status: FreemiumStatus | null
  loaded: boolean
  refreshing: boolean
  lastFetch: number
  planVisit: 'idle' | 'opened' | 'checking' | 'failed'
  refreshAfterPlanVisit: () => Promise<void>
  fetchStatus: (force?: boolean) => Promise<void>
  /** Optimistically decrement a numeric quota counter on the client. */
  decrement: (feature: NumericFreemiumKey) => void
}

type NumericFreemiumKey =
  | 'chat_remaining'
  | 'lessons_remaining'
  | 'listening_remaining'
  | 'reading_remaining'

let statusRequestId = 0
let profileRequestId = 0
let consumptionVersion = 0
let pendingStatus: Promise<void> | null = null
const DAY_MS = 86_400_000

export const useFreemiumStore = create<FreemiumStore>((set, get) => ({
  status: null,
  loaded: false,
  refreshing: false,
  lastFetch: 0,
  planVisit: 'idle',
  refreshAfterPlanVisit: async () => {
    const { user, sessionVersion } = useAuthStore.getState()
    if (!user || !['opened', 'failed'].includes(get().planVisit)) return
    const requestId = ++profileRequestId
    set({ planVisit: 'checking' })
    void get().fetchStatus(true)
    let verified = false
    try {
      const response = await apiFetch('/api/auth/me', {
        signal: AbortSignal.timeout(20_000),
      })
      if (!response.ok) return
      const profile = mapUser(await response.json())
      const current = useAuthStore.getState()
      if (
        requestId !== profileRequestId ||
        get().planVisit !== 'checking' ||
        current.sessionVersion !== sessionVersion ||
        current.user?.id !== user.id ||
        profile.id !== user.id ||
        !profile.subscription_status
      )
        return
      // Keep local preferences and the current study context intact.
      const billing = {
        subscription_status: profile.subscription_status,
        subscription_provider: profile.subscription_provider,
        subscription_ends_at: profile.subscription_ends_at,
        cancel_at_period_end: profile.cancel_at_period_end,
        trial_used: profile.trial_used,
        freemium_trial_used: profile.freemium_trial_used,
        freemium_trial_ends_at: profile.freemium_trial_ends_at,
      }
      if (
        Object.entries(billing).some(
          ([field, value]) =>
            current.user?.[field as keyof typeof billing] !== value
        )
      )
        current.setUser({ ...current.user, ...billing })
      verified = true
    } catch {
      // Retry on a subsequent return; a stale profile cannot authorize an offer.
    } finally {
      if (
        requestId === profileRequestId &&
        get().planVisit === 'checking' &&
        useAuthStore.getState().sessionVersion === sessionVersion
      )
        set({ planVisit: verified ? 'idle' : 'failed' })
    }
  },
  fetchStatus: async (force = false) => {
    const now = Date.now()
    if (!useAuthStore.getState().accessToken) return
    const { status, loaded, lastFetch } = get()
    const trialEnd = Date.parse(status?.trial_ends_at ?? '')
    const crossedTrialEnd = status?.trial_active && trialEnd <= now
    // UTC midnight also covers Monday's weekly replenishment.
    const sameDay = Math.floor(now / DAY_MS) === Math.floor(lastFetch / DAY_MS)
    if (
      !force &&
      loaded &&
      sameDay &&
      !crossedTrialEnd &&
      now - lastFetch < 60_000
    )
      return
    if (!force && pendingStatus) return pendingStatus
    const requestId = ++statusRequestId
    const version = consumptionVersion
    const { sessionVersion } = useAuthStore.getState()
    if (force) set({ lastFetch: 0, refreshing: true })
    const request = (async () => {
      try {
        const res = await apiFetch('/api/freemium/status', {
          signal: AbortSignal.timeout(20_000),
        })
        if (!res.ok) throw new Error('Quota unavailable')
        const data: FreemiumStatus = await res.json()
        if (
          requestId !== statusRequestId ||
          useAuthStore.getState().sessionVersion !== sessionVersion
        )
          return
        // A read started before a confirmed consumption may contain the old quota.
        if (version !== consumptionVersion) {
          await get().fetchStatus(true)
          return
        }
        set({ status: data, loaded: true, lastFetch: now, refreshing: false })
      } catch {
        // Keep the last known counters for existing controls, but mark them unverified.
        if (requestId === statusRequestId)
          set({ lastFetch: 0, refreshing: false })
      }
    })()
    pendingStatus = request
    try {
      await request
    } finally {
      if (requestId === statusRequestId) pendingStatus = null
    }
  },
  decrement: (feature: NumericFreemiumKey) => {
    ++consumptionVersion
    const current = get().status
    if (!current) return
    set({
      status: {
        ...current,
        [feature]: Math.max(0, current[feature] - 1),
      },
    })
  },
}))

// Clear the snapshot itself, not just its TTL: banners and paywalls read it
// directly, including while the next session's request is pending or fails.
useAuthStore.subscribe((state, previous) => {
  if (state.sessionVersion === previous.sessionVersion) return
  ++statusRequestId
  pendingStatus = null
  useFreemiumStore.setState({
    status: null,
    loaded: false,
    refreshing: false,
    lastFetch: 0,
    planVisit: 'idle',
  })
})
