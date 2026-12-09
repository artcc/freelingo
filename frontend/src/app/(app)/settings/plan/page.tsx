'use client'

import { useEffect } from 'react'
import { useRouter } from 'next/navigation'
import { BillingSection } from '@/components/settings/BillingSection'
import { useConfigStore } from '@/store/config'

export default function PlanSettingsPage() {
  const router = useRouter()
  const loaded = useConfigStore((s) => s.loaded)
  const stripeEnabled = useConfigStore((s) => s.stripeEnabled)

  useEffect(() => {
    if (loaded && !stripeEnabled) router.replace('/settings/studies#usage')
  }, [loaded, router, stripeEnabled])

  return loaded && stripeEnabled ? <BillingSection /> : null
}
