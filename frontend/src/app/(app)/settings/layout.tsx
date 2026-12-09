'use client'

import { type ReactNode, useEffect, useState } from 'react'
import { usePathname } from 'next/navigation'
import { useLocale, useTranslations } from 'next-intl'
import {
  CreditCard,
  GraduationCap,
  LayoutDashboard,
  SlidersHorizontal,
  User,
} from 'lucide-react'
import { useConfigStore } from '@/store/config'
import { PageLoading } from '@/components/ui/page-loading'
import {
  SettingsNav,
  SettingsPageHeader,
} from '@/components/settings/SettingsShell'

export default function SettingsLayout({ children }: { children: ReactNode }) {
  const pathname = usePathname()
  const locale = useLocale()
  const t = useTranslations('settings')
  const tCommon = useTranslations('common')
  const tOffer = useTranslations('premiumOffer')
  const loaded = useConfigStore((s) => s.loaded)
  const stripeEnabled = useConfigStore((s) => s.stripeEnabled)
  const load = useConfigStore((s) => s.load)
  const [failed, setFailed] = useState(false)
  const showPlan = loaded && stripeEnabled
  const collator = new Intl.Collator(locale)
  const sections = [
    { href: '/settings/account', label: t('accountPrivacy'), icon: User },
    {
      href: '/settings/preferences',
      label: t('preferences'),
      icon: SlidersHorizontal,
    },
    { href: '/settings/studies', label: t('studies'), icon: GraduationCap },
  ]
  if (showPlan) {
    sections.push({
      href: '/settings/plan',
      label: tOffer('planSection'),
      icon: CreditCard,
    })
  }
  sections.sort((a, b) => collator.compare(a.label, b.label))
  const overview = {
    href: '/settings',
    label: t('sectionSummary'),
    icon: LayoutDashboard,
  }
  const items = [overview, ...sections]
  const current = items.find((item) => item.href === pathname)

  useEffect(() => {
    if (loaded || failed) return
    let active = true
    void load().then(() => {
      // Failed requests resolve without marking the shared configuration as loaded.
      if (active && !useConfigStore.getState().loaded) setFailed(true)
    })
    return () => {
      active = false
    }
  }, [failed, load, loaded])

  // On direct entry the auth layout can finish loading after the browser's anchor scroll.
  useEffect(() => {
    const id = window.location.hash.slice(1)
    if (id) document.getElementById(id)?.scrollIntoView()
  }, [pathname])

  return (
    <div className="mx-auto max-w-6xl space-y-4 p-6">
      <SettingsPageHeader
        eyebrow={t('title')}
        title={current?.label ?? t('title')}
      />
      <SettingsNav label={t('title')} items={items} pathname={pathname} />
      {!loaded && failed ? (
        <div className="border-fl-border bg-fl-surface space-y-3 border p-6">
          <p role="alert" className="text-fl-error-fg text-sm">
            {tCommon('errorMessage')}
          </p>
          <button
            type="button"
            className="text-fl-accent text-sm underline"
            onClick={() => setFailed(false)}
          >
            {tCommon('retry')}
          </button>
        </div>
      ) : pathname === '/settings/plan' && !showPlan ? (
        <PageLoading fullScreen={false} />
      ) : null}
      {children}
    </div>
  )
}
