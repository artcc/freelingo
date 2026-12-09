'use client'

import { SummarySection } from '@/components/settings/SummarySection'
import { useLegacySettingsLink } from '@/hooks/useLegacySettingsLink'

const legacyDestinations = new Map([
  ['#account', '/settings/account'],
  ['#preferences', '/settings/preferences#theme'],
  ['#voice', '/settings/studies#conversation'],
  ['#plan', '/settings/plan'],
  ['#community', '/help/review'],
  ['#legal', '/settings/account#privacy'],
])

export default function SettingsOverviewPage() {
  useLegacySettingsLink(legacyDestinations)
  return <SummarySection />
}
