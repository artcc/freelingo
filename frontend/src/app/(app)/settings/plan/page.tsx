'use client'

import { useEffect, useState } from 'react'
import { useRouter } from 'next/navigation'
import { useTranslations } from 'next-intl'
import { BillingSection } from '@/components/settings/BillingSection'
import { useAuthStore } from '@/store/auth'
import { useConfigStore } from '@/store/config'

export default function PlanSettingsPage() {
  const router = useRouter()
  const t = useTranslations('premiumOffer')
  const userId = useAuthStore((s) => s.user?.id)
  // The new tab restores a shared cookie, which can belong to a different account.
  // The fragment is a local mismatch check only; it never authenticates the visitor.
  const [expectedAccount] = useState(() =>
    typeof window === 'undefined'
      ? null
      : new URLSearchParams(window.location.hash.slice(1)).get('account')
  )
  const loaded = useConfigStore((s) => s.loaded)
  const stripeEnabled = useConfigStore((s) => s.stripeEnabled)

  useEffect(() => {
    if (expectedAccount === String(userId)) {
      window.history.replaceState(
        window.history.state,
        '',
        window.location.pathname + window.location.search
      )
    }
  }, [expectedAccount, userId])

  useEffect(() => {
    if (loaded && !stripeEnabled) router.replace('/settings/studies#usage')
  }, [loaded, router, stripeEnabled])

  if (expectedAccount !== null && expectedAccount !== String(userId))
    return (
      <p role="alert" className="text-fl-error-fg text-sm">
        {t('lastFree.accountChanged')}
      </p>
    )

  return loaded && stripeEnabled ? <BillingSection /> : null
}
