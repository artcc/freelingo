'use client'

import { useEffect, useRef, useState } from 'react'
import { useTranslations } from 'next-intl'
import { PremiumBenefits } from '@/components/billing/PremiumBenefits'
import { SubscriptionPlanOptions } from '@/components/billing/SubscriptionPlanButtons'
import { PageLoading } from '@/components/ui/page-loading'
import { useBillingPortal } from '@/hooks/useBillingPortal'
import { useLandingSubscription } from '@/hooks/useLandingSubscription'
import { restoreAccessToken } from '@/lib/api'
import { createCheckout } from '@/lib/billing'
import type { BillingInterval } from '@/lib/billing-copy'
import { useAuthStore } from '@/store/auth'

interface PricingSectionProps {
  allowRegistration: boolean
  stripeEnabled: boolean
  trialDays: number
  hasSession: boolean
  priceMonthly: number
  priceYearly: number
}

export default function PricingSection({
  allowRegistration,
  stripeEnabled,
  trialDays,
  hasSession,
  priceMonthly,
  priceYearly,
}: PricingSectionProps) {
  const tBilling = useTranslations('billing')
  const sessionVersion = useAuthStore((s) => s.sessionVersion)
  const lookup = useLandingSubscription(stripeEnabled && hasSession)
  const paymentRecovery = lookup?.paymentRecovery === true
  const portal = useBillingPortal({
    paymentRecovery: stripeEnabled && hasSession && paymentRecovery,
    restoreSession: true,
  })
  const [checkoutLoading, setCheckoutLoading] =
    useState<BillingInterval | null>(null)
  const [checkoutError, setCheckoutError] = useState<string | null>(null)
  const checkoutRequest = useRef<AbortController | null>(null)
  useEffect(() => {
    setCheckoutLoading(null)
    setCheckoutError(null)
    return () => checkoutRequest.current?.abort()
  }, [sessionVersion, portal.canChoosePlan])

  if (!stripeEnabled) return null

  if (hasSession && !lookup) {
    return (
      <section className="mx-auto flex min-h-80 w-full max-w-5xl items-center justify-center px-6 pb-24">
        <PageLoading fullScreen={false} />
      </section>
    )
  }

  if (hasSession && lookup?.subscribed) return null

  if (hasSession && paymentRecovery && !portal.canChoosePlan) {
    return (
      <section className="mx-auto w-full max-w-5xl px-6 pb-24">
        <div className="border-fl-border bg-fl-surface mx-auto max-w-2xl space-y-3 border p-6 font-sans">
          <h2 className="text-fl-fg text-xl font-bold tracking-tight">
            {tBilling('pastDueTitle')}
          </h2>
          <p className="text-fl-muted-1 text-sm leading-relaxed">
            {tBilling('pastDueDesc')}
          </p>
          <button
            type="button"
            onClick={portal.openPortal}
            disabled={portal.loading}
            className="text-fl-accent focus-visible:outline-fl-accent inline-block text-sm font-semibold underline underline-offset-4 focus-visible:outline-2 focus-visible:outline-offset-2 disabled:opacity-50"
          >
            {portal.loading ? '...' : tBilling('updatePayment')}
          </button>
          {portal.error && (
            <p className="text-fl-error text-sm" role="alert">
              {portal.error}
            </p>
          )}
        </div>
      </section>
    )
  }

  async function startCheckout(plan: BillingInterval) {
    if (checkoutLoading) return
    const controller = new AbortController()
    checkoutRequest.current = controller
    const { sessionVersion } = useAuthStore.getState()
    const obsolete = () =>
      controller.signal.aborted ||
      useAuthStore.getState().sessionVersion !== sessionVersion
    setCheckoutLoading(plan)
    setCheckoutError(null)

    try {
      if (!useAuthStore.getState().accessToken) {
        await restoreAccessToken(controller.signal)
      }
      if (obsolete()) return

      const url = await createCheckout(plan, controller.signal)
      if (obsolete()) return
      if (url) window.location.assign(url)
    } catch {
      if (obsolete()) return
      setCheckoutError(tBilling('checkoutError'))
    } finally {
      if (!obsolete()) setCheckoutLoading(null)
    }
  }

  return (
    <section className="mx-auto w-full max-w-5xl px-6 pb-24">
      <div className="mb-8 text-center">
        <h2 className="text-fl-fg mb-2 font-sans text-xl font-bold tracking-tight">
          {tBilling('pricingTitle')}
        </h2>
        <p className="text-fl-muted-1 mx-auto max-w-2xl font-sans text-sm leading-relaxed">
          {tBilling('pricingContext')}
        </p>
      </div>
      <div className="border-fl-border bg-fl-surface mx-auto max-w-2xl space-y-4 border p-6 font-sans">
        <PremiumBenefits />
        <SubscriptionPlanOptions
          priceMonthly={priceMonthly}
          priceYearly={priceYearly}
          trialDays={trialDays}
          trialUsed={
            hasSession ? lookup?.trialUsed : allowRegistration ? false : null
          }
          preferredPlan="monthly"
          showPlanDetails
          action={
            hasSession
              ? { onCheckout: startCheckout, loading: checkoutLoading }
              : { entryPath: allowRegistration ? '/register' : '/login' }
          }
          error={checkoutError}
        />
      </div>
    </section>
  )
}
