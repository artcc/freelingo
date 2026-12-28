'use client'

import Link from 'next/link'
import { useTranslations } from 'next-intl'
import { useFreemiumStore } from '@/store/freemium'
import { useAuthStore, isSubscribed } from '@/store/auth'
import { useConfigStore } from '@/store/config'
import { useTrialStatus } from '@/hooks/useTrialStatus'

interface FreemiumQuotaBannerProps {
  feature:
    | 'chat'
    | 'lessons'
    | 'listening'
    | 'reading'
    | 'voice'
    | 'games'
    | 'grammar_practice'
    | 'situations'
  className?: string
  informational?: boolean
}

export function FreemiumQuotaBanner({
  feature,
  className = '',
  informational = false,
}: FreemiumQuotaBannerProps) {
  const t = useTranslations('freemium')
  const tPremium = useTranslations('premiumOffer')
  const user = useAuthStore((s) => s.user)
  const stripeEnabled = useConfigStore((s) => s.stripeEnabled)
  const status = useFreemiumStore((s) => s.status)
  const refreshing = useFreemiumStore(
    (s) => informational && (s.refreshing || s.planVisit === 'checking')
  )
  const { freemiumTrialActive: trial, freemiumTrialDaysLeft: trialDaysLeft } =
    useTrialStatus()

  if (!stripeEnabled) return null
  if (isSubscribed(user, stripeEnabled)) return null

  if (trial) {
    return (
      <div
        className={`border-fl-border bg-fl-surface flex items-center justify-between border px-3 py-2 font-mono text-xs ${className}`}
      >
        <span className="text-fl-muted-2">
          ★ {t('trialDaysLeft', { days: trialDaysLeft })}
        </span>
        <Link href="/settings/plan" className="fl-btn-text fl-btn-compact">
          {t('trialUnlimited')}
        </Link>
      </div>
    )
  }

  if (!status) return null
  if (
    feature === 'situations' &&
    (status.situations_remaining === undefined ||
      status.situations_limit === undefined)
  )
    return null
  if (
    feature === 'grammar_practice' &&
    (status.grammar_practice_remaining === undefined ||
      status.grammar_practice_limit === undefined)
  )
    return null

  const limits: Record<
    string,
    { remaining: number; limit: number; label: string }
  > = {
    situations: {
      remaining: status.situations_remaining ?? 0,
      limit: status.situations_limit ?? 0,
      label: t('situationsLabel'),
    },
    grammar_practice: {
      remaining: status.grammar_practice_remaining ?? 0,
      limit: status.grammar_practice_limit ?? 0,
      label: t('grammarPracticeLabel'),
    },
    games: {
      remaining: status.games_remaining,
      limit: status.games_limit,
      label: t('gamesLabel'),
    },
    chat: {
      remaining: status.chat_remaining,
      limit: status.chat_limit,
      label: t('chatLabel'),
    },
    lessons: {
      remaining: status.lessons_remaining,
      limit: status.lessons_limit,
      label: t('lessonsLabel'),
    },
    listening: {
      remaining: status.listening_remaining,
      limit: status.listening_limit,
      label: t('listeningLabel'),
    },
    reading: {
      remaining: status.reading_remaining,
      limit: status.reading_limit,
      label: t('readingLabel'),
    },
    voice: {
      remaining: Math.ceil(status.voice_remaining_seconds / 60),
      limit: Math.ceil(status.voice_limit_seconds / 60),
      label: t('voiceLabel'),
    },
  }

  const info = limits[feature]
  if (!info) return null
  // Avoid flashing the old low-balance banner while the contextual offer is checked.
  if (refreshing && info.remaining === 1 && info.limit > 0) {
    if (feature === 'chat' || feature === 'grammar_practice') return null
    return <div aria-hidden="true" className={`h-16 md:h-11 ${className}`} />
  }

  // Feature blocked entirely for free users (limit === 0)
  if (info.limit === 0) {
    return (
      <div
        className={`border-fl-border bg-fl-surface flex items-center justify-between border px-3 py-2 font-mono text-xs ${className}`}
      >
        <span className="text-fl-muted-2">{info.label}</span>
        <Link href="/settings/plan" className="fl-btn-text fl-btn-compact">
          {t('requiresSubscription')}
        </Link>
      </div>
    )
  }

  const pct = info.limit > 0 ? (info.remaining / info.limit) * 100 : 100
  const low = info.remaining <= 1 || pct <= 25

  return (
    <div
      className={`border-fl-border bg-fl-surface flex flex-wrap items-center justify-between gap-2 border px-3 py-2 font-mono text-xs ${className}`}
    >
      <span className="text-fl-muted-2">
        {info.label}:{' '}
        <span className={low ? 'text-red-500' : 'text-fl-muted-1'}>
          {info.remaining}/{info.limit}
        </span>
      </span>
      {low && !(informational && info.remaining > 0) && (
        <Link href="/settings/plan" className="fl-btn-text fl-btn-compact">
          {t('freeLimit')}
        </Link>
      )}
      {low && (
        <span className="text-fl-muted-2 w-full font-sans text-xs leading-relaxed">
          {tPremium(
            feature === 'voice' ||
              feature === 'situations' ||
              feature === 'listening' ||
              feature === 'reading'
              ? 'weeklyReset'
              : 'dailyReset'
          )}
        </span>
      )}
    </div>
  )
}
