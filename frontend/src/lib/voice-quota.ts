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
