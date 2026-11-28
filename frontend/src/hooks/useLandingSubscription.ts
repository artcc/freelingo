'use client'

import { useEffect, useState } from 'react'
import { getLandingSubscriptionState } from '@/lib/landing-subscription'
import { isSubscribed, needsPaymentRecovery, useAuthStore } from '@/store/auth'

type LandingLookup = Awaited<ReturnType<typeof getLandingSubscriptionState>> & {
  sessionVersion: number
}

export function useLandingSubscription(enabled: boolean) {
  const sessionVersion = useAuthStore((s) => s.sessionVersion)
  const [lookup, setLookup] = useState<LandingLookup | null>(null)

  useEffect(() => {
    setLookup(null)
    if (!enabled) return
    let ignoreLookup = false
    void getLandingSubscriptionState().then((state) => {
      if (
        !ignoreLookup &&
        useAuthStore.getState().sessionVersion === sessionVersion
      ) {
        setLookup({ ...state, sessionVersion })
      }
    })
    // Checkout refreshes the profile before returning an already-active result.
    const unsubscribe = useAuthStore.subscribe((current, previous) => {
      const user = current.user
      if (
        current.sessionVersion !== sessionVersion ||
        user === previous.user ||
        !user?.subscription_status
      )
        return
      ignoreLookup = true
      setLookup({
        subscribed: isSubscribed(user, true),
        paymentRecovery: needsPaymentRecovery(user),
        trialUsed: user.trial_used ?? null,
        sessionVersion,
      })
    })
    return () => {
      ignoreLookup = true
      unsubscribe()
    }
  }, [enabled, sessionVersion])

  return enabled && lookup?.sessionVersion === sessionVersion ? lookup : null
}
