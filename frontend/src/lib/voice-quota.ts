import type { QuotaStatus } from '@/types/api'

export function isCount(value: unknown): value is number {
  return typeof value === 'number' && Number.isSafeInteger(value) && value >= 0
}

/** General account limits apply even with a positive freemium voice balance. */
export function voiceAllowance(quota: QuotaStatus | null) {
  if (!quota) return
  const {
    daily_remaining_seconds: daily,
    weekly_remaining_seconds: weekly,
    sessions_this_week: sessions,
    sessions_limit: sessionLimit,
    tokens_this_month: tokens,
    tokens_monthly_limit: tokenLimit,
  } = quota
  if (
    isCount(tokens) &&
    isCount(tokenLimit) &&
    tokenLimit > 0 &&
    tokens >= tokenLimit
  )
    return { seconds: 0, reason: 'quotaExceededTokens' } as const
  if (daily === 0) return { seconds: 0, reason: 'quotaExceededTime' } as const
  if (weekly === 0)
    return { seconds: 0, reason: 'quotaExceededWeekly' } as const
  if (
    isCount(sessions) &&
    isCount(sessionLimit) &&
    sessionLimit > 0 &&
    sessions >= sessionLimit
  )
    return { seconds: 0, reason: 'quotaExceededSessions' } as const
  if (
    !(daily === null || isCount(daily)) ||
    !(weekly === null || isCount(weekly)) ||
    !isCount(sessions) ||
    !isCount(sessionLimit) ||
    !isCount(tokens) ||
    !isCount(tokenLimit)
  )
    return
  return { seconds: Math.min(daily ?? Infinity, weekly ?? Infinity) }
}

/** Daily, weekly and monthly voice counters all roll over at a UTC midnight. */
export function onVoiceQuotaReset(refresh: () => void) {
  const dayMs = 86_400_000
  let day = Math.floor(Date.now() / dayMs)
  let timer: ReturnType<typeof setTimeout>

  function schedule() {
    clearTimeout(timer)
    const now = Date.now()
    const currentDay = Math.floor(now / dayMs)
    if (currentDay !== day) {
      day = currentDay
      refresh()
    }
    timer = setTimeout(schedule, (day + 1) * dayMs - now)
  }

  schedule()
  document.addEventListener('visibilitychange', schedule)
  return () => {
    clearTimeout(timer)
    document.removeEventListener('visibilitychange', schedule)
  }
}
