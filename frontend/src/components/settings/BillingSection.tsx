'use client'

import { Suspense } from 'react'
import { Loader2 } from 'lucide-react'
import { useSearchParams } from 'next/navigation'
import { useLocale, useTranslations } from 'next-intl'
import { useBillingPortal } from '@/hooks/useBillingPortal'
import { useTrialStatus } from '@/hooks/useTrialStatus'
import { useAuthStore, isSubscribed, needsPaymentRecovery } from '@/store/auth'
import { useConfigStore } from '@/store/config'
import { SubscriptionPlanButtons } from '@/components/billing/SubscriptionPlanButtons'
import { PremiumBenefits } from '@/components/billing/PremiumBenefits'
import { getSelectedPlan } from '@/lib/checkout-navigation'

const providerNames = {
  apple: 'Apple',
  android: 'Google Play',
  stripe: 'Stripe',
}

function SelectedPlanButtons() {
  const searchParams = useSearchParams()
  return (
    <SubscriptionPlanButtons
      preferredPlan={getSelectedPlan(searchParams.get('plan')) ?? 'monthly'}
      showPlanDetails
    />
  )
}

export function BillingSection() {
  const tBilling = useTranslations('billing')
  const tOffer = useTranslations('premiumOffer')
  const locale = useLocale()
  const user = useAuthStore((s) => s.user)
  const stripeEnabled = useConfigStore((s) => s.stripeEnabled)
  const paymentRecovery = needsPaymentRecovery(user)
  const {
    openPortal,
    loading: portalLoading,
    error: portalError,
    canChoosePlan,
  } = useBillingPortal({ paymentRecovery: stripeEnabled && paymentRecovery })
  const subscribed = isSubscribed(user, stripeEnabled)
  const provider = user?.subscription_provider
  const showPortal = subscribed || (paymentRecovery && !canChoosePlan)
  const { freemiumTrialActive } = useTrialStatus()
  const noCardTrial = freemiumTrialActive && !subscribed && !paymentRecovery

  if (!stripeEnabled) return null

  return (
    <div className="border-fl-border bg-fl-surface border p-6 font-sans">
      <div className="border-fl-border mb-4 flex items-center gap-2 border-b pb-4">
        <span className="text-fl-label text-fl-muted-2" aria-hidden="true">
          ●
        </span>
        <h2 className="text-fl-fg text-base font-semibold">
          {tBilling('section')}
        </h2>
      </div>
      <div className="space-y-4">
        {/* Status badge */}
        <div className="flex flex-wrap items-center justify-between gap-2">
          <span className="text-fl-muted-1 text-sm">{tBilling('status')}</span>
          <span
            className={`border px-2.5 py-1 text-sm font-semibold ${
              user?.subscription_status === 'active' &&
              !user?.cancel_at_period_end
                ? 'border-green-600/40 text-green-500'
                : user?.subscription_status === 'active' &&
                    user?.cancel_at_period_end
                  ? 'border-fl-accent/40 text-fl-accent'
                  : user?.subscription_status === 'trialing' || noCardTrial
                    ? 'border-fl-accent/40 text-fl-accent'
                    : paymentRecovery
                      ? 'border-yellow-500/40 text-yellow-500'
                      : 'border-fl-border text-fl-muted-3'
            }`}
          >
            {user?.subscription_status === 'active' &&
              !user?.cancel_at_period_end &&
              tBilling('statusActive')}
            {user?.subscription_status === 'active' &&
              user?.cancel_at_period_end &&
              tBilling('statusCanceling')}
            {user?.subscription_status === 'trialing' &&
              tBilling('statusTrialing')}
            {user?.subscription_status === 'past_due' &&
              tBilling('statusPastDue')}
            {user?.subscription_status === 'unpaid' && tBilling('statusUnpaid')}
            {user?.subscription_status === 'paused' && tBilling('statusPaused')}
            {noCardTrial && tOffer('noCardTrialStatus')}
            {!noCardTrial &&
              user?.subscription_status === 'incomplete' &&
              tBilling('statusIncomplete')}
            {!noCardTrial &&
              user?.subscription_status === 'incomplete_expired' &&
              tBilling('statusIncompleteExpired')}
            {!noCardTrial &&
              user?.subscription_status === 'canceled' &&
              tBilling('statusCanceled')}
            {!noCardTrial &&
              (!user?.subscription_status ||
                user?.subscription_status === 'none') &&
              tBilling('statusNone')}
          </span>
        </div>

        {subscribed && provider && (
          <p className="text-fl-muted-1 text-sm">
            {tBilling('managedBy', { provider: providerNames[provider] })}
          </p>
        )}

        {noCardTrial && user?.freemium_trial_ends_at && (
          <p className="border-fl-accent/30 bg-fl-accent/5 text-fl-muted-1 border p-3 text-sm leading-relaxed">
            {tOffer('noCardTrialDescription', {
              date: new Date(user.freemium_trial_ends_at).toLocaleDateString(
                locale
              ),
            })}
          </p>
        )}

        {/* Next billing / end date */}
        {user?.subscription_ends_at &&
          (user.subscription_status === 'active' ||
            user.subscription_status === 'trialing' ||
            user.subscription_status === 'past_due' ||
            user.subscription_status === 'unpaid' ||
            user.subscription_status === 'paused' ||
            user.subscription_status === 'canceled' ||
            user.cancel_at_period_end) &&
          new Date(user.subscription_ends_at) > new Date() && (
            <div className="flex flex-wrap items-center justify-between gap-2">
              <span className="text-fl-muted-1 text-sm">
                {user.subscription_status === 'canceled' ||
                user.cancel_at_period_end
                  ? tBilling('accessUntil')
                  : tBilling('nextBilling')}
              </span>
              <span className="text-fl-muted-1 text-sm">
                {new Date(user.subscription_ends_at).toLocaleDateString(locale)}
              </span>
            </div>
          )}

        {paymentRecovery && !canChoosePlan && (
          <div className="border border-yellow-500/30 bg-yellow-500/5 p-3">
            <p className="text-sm font-semibold text-yellow-500">
              {tBilling('pastDueTitle')}
            </p>
            <p className="text-fl-muted-1 mt-2 text-sm leading-relaxed">
              {tBilling('pastDueDesc')}
            </p>
          </div>
        )}

        {!showPortal && (
          <div className="border-fl-border border-t pt-4">
            <PremiumBenefits />
          </div>
        )}

        {/* Manage or subscribe button */}
        {showPortal ? (
          <button
            onClick={openPortal}
            aria-disabled={portalLoading}
            aria-busy={portalLoading}
            className="fl-btn-secondary w-full"
          >
            {portalLoading && (
              <Loader2
                aria-hidden="true"
                className="size-4 shrink-0 animate-spin motion-reduce:animate-none"
              />
            )}
            {tBilling(paymentRecovery ? 'updatePayment' : 'manage')}
          </button>
        ) : (
          <Suspense
            fallback={
              <SubscriptionPlanButtons
                preferredPlan="monthly"
                showPlanDetails
              />
            }
          >
            <SelectedPlanButtons />
          </Suspense>
        )}

        {portalError && (
          <p className="text-fl-error text-sm" role="alert">
            {portalError}
          </p>
        )}
      </div>
    </div>
  )
}
