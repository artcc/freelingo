import { requestAccessToken } from '@/lib/api'
import {
  isSubscribed,
  needsPaymentRecovery,
  useAuthStore,
  type User,
} from '@/store/auth'

interface LandingSubscriptionState {
  subscribed: boolean
  paymentRecovery: boolean
  trialUsed: boolean | null
}

let subscriptionStatusPromise: Promise<LandingSubscriptionState> | null = null
let subscriptionSession: number | null = null
let lastVerified: {
  sessionVersion: number
  profileAtRead: User | null
  subscribed: boolean
  paymentRecovery: boolean
} | null = null

export async function getLandingSubscriptionState(): Promise<LandingSubscriptionState> {
  const {
    sessionVersion,
    accessToken,
    user: profileAtRead,
  } = useAuthStore.getState()
  if (subscriptionStatusPromise && subscriptionSession === sessionVersion)
    return subscriptionStatusPromise
  subscriptionSession = sessionVersion
  if (lastVerified?.sessionVersion !== sessionVersion) lastVerified = null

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
    const status = me.subscription_status
    const current = useAuthStore.getState()
    if (current.sessionVersion !== sessionVersion)
      throw new DOMException('Authentication session changed', 'AbortError')
    // A sibling may already have published this renewal or a later one.
    if (current.accessToken !== access_token) {
      if (current.accessToken !== accessToken)
        throw new DOMException('Authentication token changed', 'AbortError')
      current.setTokens(access_token)
    }
    const state = {
      subscribed: status === 'active' || status === 'trialing',
      paymentRecovery: needsPaymentRecovery(me),
      trialUsed: typeof me.trial_used === 'boolean' ? me.trial_used : null,
    }
    lastVerified = {
      sessionVersion,
      profileAtRead,
      subscribed: state.subscribed,
      paymentRecovery: state.paymentRecovery,
    }
    return state
  })()
    .catch(() => {
      const current = useAuthStore.getState()
      if (
        current.sessionVersion === sessionVersion &&
        lastVerified?.sessionVersion === sessionVersion &&
        lastVerified.profileAtRead === current.user
      ) {
        return {
          subscribed: lastVerified.subscribed,
          paymentRecovery: lastVerified.paymentRecovery,
          trialUsed: null,
        }
      }
      const user =
        current.sessionVersion === sessionVersion ? current.user : null
      return {
        subscribed: isSubscribed(user, true),
        paymentRecovery: needsPaymentRecovery(user),
        trialUsed: null,
      }
    })
    .finally(() => {
      // Share the in-flight read with navigation, but recheck billing on the next visit.
      if (subscriptionStatusPromise === promise)
        subscriptionStatusPromise = null
    })
  subscriptionStatusPromise = promise

  return subscriptionStatusPromise
}
