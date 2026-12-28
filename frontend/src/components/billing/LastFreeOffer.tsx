'use client'

import { useId } from 'react'
import { useTranslations } from 'next-intl'
import { useTrialStatus } from '@/hooks/useTrialStatus'
import { useAuthStore } from '@/store/auth'
import { useConfigStore } from '@/store/config'
import { useFreemiumStore } from '@/store/freemium'
import { FreemiumQuotaBanner } from './FreemiumQuotaBanner'

type Feature =
  'chat' | 'listening' | 'reading' | 'games' | 'situations' | 'grammar_practice'

/** Presentation only. Never infer a free allowance from an unknown account or a failed read. */
export function useFreeOfferStatus() {
  const user = useAuthStore((s) => s.user)
  const enabled = useConfigStore((s) => s.loaded && s.stripeEnabled)
  const { freemiumTrialActive } = useTrialStatus()
  const status = useFreemiumStore((s) =>
    s.loaded &&
    s.lastFetch > 0 &&
    (s.planVisit === 'idle' || s.planVisit === 'opened')
      ? s.status
      : null
  )
  if (
    !enabled ||
    !user ||
    (user.subscription_status !== 'none' &&
      user.subscription_status !== 'canceled' &&
      user.subscription_status !== 'incomplete_expired') ||
    freemiumTrialActive ||
    status?.trial_active !== false
  )
    return null
  return status
}

export function useLastFreeOffer(feature: Feature) {
  const status = useFreeOfferStatus()
  const maintenance = useConfigStore((s) => s.maintenanceMode)
  const admin = useAuthStore((s) => s.user?.role === 'admin')
  const limit = status?.[`${feature}_limit`]
  return (
    (!maintenance || admin) &&
    Number.isSafeInteger(limit) &&
    (limit ?? 0) > 0 &&
    status?.[`${feature}_remaining`] === 1
  )
}

export function PremiumPlanLink({
  className,
  onVisit,
}: {
  className: string
  onVisit?: () => void
}) {
  const t = useTranslations('premiumOffer')
  const userId = useAuthStore((s) => s.user?.id)
  const description = useId()
  if (!userId) return null
  function trackVisit() {
    onVisit?.()
    useFreemiumStore.setState({ planVisit: 'opened' })
  }
  return (
    <a
      href={`/settings/plan#account=${userId}`}
      target="_blank"
      rel="noopener noreferrer"
      aria-describedby={description}
      className={className}
      onClick={trackVisit}
      onContextMenu={trackVisit}
      onAuxClick={(event) => {
        if (event.button === 1) trackVisit()
      }}
    >
      {t('viewPremium')}
      <span id={description} hidden>
        {t('lastFree.newTab')}
      </span>
    </a>
  )
}

export function LastFreeOffer({
  feature,
  className = '',
  onVisit,
}: {
  feature: Feature
  className?: string
  onVisit?: () => void
}) {
  const t = useTranslations('premiumOffer')
  const key =
    feature === 'listening' || feature === 'reading' ? 'exercise' : feature
  return (
    <div
      className={`text-fl-muted-1 flex min-w-0 flex-wrap items-center gap-x-1 font-sans text-sm leading-5 ${className}`}
    >
      <span className="min-w-0 wrap-anywhere">{t(`lastFree.${key}`)}</span>
      <PremiumPlanLink
        className="fl-btn-text fl-btn-compact text-fl-accent underline"
        onVisit={onVisit}
      />
    </div>
  )
}

export function QuotaWithOffer({
  feature,
  available,
  className = '',
}: {
  feature: 'reading' | 'listening' | 'games'
  available: boolean
  className?: string
}) {
  const eligible = useLastFreeOffer(feature)
  return available && eligible ? (
    <LastFreeOffer
      feature={feature}
      className={`border-fl-border bg-fl-surface border px-3 py-1 ${className}`}
    />
  ) : (
    <FreemiumQuotaBanner
      feature={feature}
      informational
      className={className}
    />
  )
}
