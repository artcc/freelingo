'use client'

import { useLayoutEffect, useRef, useState } from 'react'
import { useTranslations } from 'next-intl'
import { apiFetch, restoreAccessToken } from '@/lib/api'
import { useAuthStore } from '@/store/auth'

export function useBillingPortal({
  paymentRecovery = false,
  restoreSession = false,
} = {}) {
  const t = useTranslations('billing')
  const sessionVersion = useAuthStore((s) => s.sessionVersion)
  const getRecoveryScope = (s: ReturnType<typeof useAuthStore.getState>) =>
    paymentRecovery
      ? `${s.sessionVersion}:${s.user?.id}:${s.user?.subscription_status}`
      : null
  const recoveryScope = useAuthStore(getRecoveryScope)
  const request = useRef<AbortController | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [missingSubscriptionFor, setMissingSubscriptionFor] = useState<
    string | null
  >(null)

  // Cancel the previous scope before the newly rendered portal button can be used.
  useLayoutEffect(() => {
    setLoading(false)
    setError(null)
    setMissingSubscriptionFor(null)
    return () => request.current?.abort()
  }, [sessionVersion, recoveryScope])

  async function openPortal() {
    if (request.current && !request.current.signal.aborted) return
    const controller = new AbortController()
    const obsolete = () => {
      const current = useAuthStore.getState()
      return (
        controller.signal.aborted ||
        current.sessionVersion !== sessionVersion ||
        getRecoveryScope(current) !== recoveryScope
      )
    }
    if (obsolete()) return
    request.current = controller
    setLoading(true)
    setError(null)
    try {
      if (restoreSession && !useAuthStore.getState().accessToken) {
        await restoreAccessToken(controller.signal)
        if (obsolete()) return
      }
      const response = await apiFetch('/api/billing/portal', {
        method: 'POST',
        signal: controller.signal,
      })
      if (obsolete()) return
      if (recoveryScope !== null && response.status === 400) {
        const body = await response.json()
        if (obsolete()) return
        if (body?.detail === 'No active subscription found') {
          setMissingSubscriptionFor(recoveryScope)
          return
        }
      }
      if (!response.ok) throw new Error('Billing portal unavailable')
      const { url } = await response.json()
      if (obsolete()) return
      window.location.assign(url)
    } catch {
      if (!obsolete()) setError(t('portalError'))
    } finally {
      if (!obsolete()) setLoading(false)
      if (request.current === controller) request.current = null
    }
  }

  return {
    openPortal,
    loading,
    error,
    canChoosePlan:
      recoveryScope !== null && missingSubscriptionFor === recoveryScope,
  }
}
