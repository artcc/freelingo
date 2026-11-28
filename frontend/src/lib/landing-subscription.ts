import { requestAccessToken } from '@/lib/api'
import { needsPaymentRecovery, useAuthStore, type User } from '@/store/auth'

interface LandingSubscriptionState {
  subscribed: boolean
  paymentRecovery: boolean
  trialUsed: boolean | null
}

let subscriptionStatusPromise: Promise<LandingSubscriptionState> | null = null
let subscriptionSession: number | null = null

export async function getLandingSubscriptionState(): Promise<LandingSubscriptionState> {
  const { sessionVersion } = useAuthStore.getState()
  if (subscriptionStatusPromise && subscriptionSession === sessionVersion)
    return subscriptionStatusPromise
  subscriptionSession = sessionVersion

  const promise = (async () => {
    // An in-memory token can have expired while browsing public pages. Share
    // refresh before /me, without apiFetch's authenticated-page redirect.
    const access_token = await requestAccessToken()
    if (useAuthStore.getState().sessionVersion !== sessionVersion)
      throw new DOMException('Authentication session changed', 'AbortError')

    const meRes = await fetch('/api/auth/me', {
      headers: { Authorization: `Bearer ${access_token}` },
      credentials: 'include',
    })
    if (!meRes.ok) throw new Error('Subscription lookup failed')

    const me: Pick<User, 'subscription_status' | 'trial_used'> =
      await meRes.json()
    if (useAuthStore.getState().sessionVersion !== sessionVersion)
      throw new DOMException('Authentication session changed', 'AbortError')
    const status = me.subscription_status
    return {
      subscribed: status === 'active' || status === 'trialing',
      paymentRecovery: needsPaymentRecovery(me),
      trialUsed: typeof me.trial_used === 'boolean' ? me.trial_used : null,
    }
  })()
    .catch(() => ({
      subscribed: false,
      paymentRecovery: false,
      trialUsed: null,
    }))
    .finally(() => {
      // Share the in-flight read with navigation, but recheck billing on the next visit.
      if (subscriptionStatusPromise === promise)
        subscriptionStatusPromise = null
    })
  subscriptionStatusPromise = promise

  return subscriptionStatusPromise
}

export async function hasActiveLandingSubscription(): Promise<boolean> {
  const state = await getLandingSubscriptionState()
  return state.subscribed
}
