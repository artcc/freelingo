'use client'

import { useLegacySettingsLink } from '@/hooks/useLegacySettingsLink'

const legacyDestinations = new Map([
  ['#account', '/settings/account'],
  ['#preferences', '/settings/preferences#theme'],
  ['#voice', '/settings/studies#conversation'],
  ['#plan', '/settings/plan'],
  ['#community', '/help/review'],
  ['#legal', '/settings/account#privacy'],
])

export default function SettingsPage() {
  useLegacySettingsLink(legacyDestinations, '/settings/account')
  return null
}
