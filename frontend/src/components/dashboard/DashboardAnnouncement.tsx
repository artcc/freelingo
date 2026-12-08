'use client'

import { useState } from 'react'
import { useLocale, useTranslations } from 'next-intl'
import { Megaphone, X } from 'lucide-react'

import { apiFetch } from '@/lib/api'
import { useAuthStore } from '@/store/auth'
import { useConfigStore } from '@/store/config'

export function DashboardAnnouncement() {
  const locale = useLocale()
  const t = useTranslations('dashboard')
  const banner = useConfigStore((state) => state.dashboardBanner)
  const dismissedRevision = useAuthStore(
    (state) => state.user?.dismissed_dashboard_banner_revision
  )
  const setDismissedRevision = useAuthStore(
    (state) => state.setDismissedDashboardBannerRevision
  )
  const sessionVersion = useAuthStore((state) => state.sessionVersion)
  const [dismissal, setDismissal] = useState<{
    sessionVersion: number
    status: 'pending' | 'error'
  } | null>(null)
  const status =
    dismissal?.sessionVersion === sessionVersion ? dismissal.status : null

  if (!banner || dismissedRevision === banner.revision) return null

  const fallbackLocales = Object.keys(banner.translations).filter(
    (key) => !locale.startsWith('zh-') || !key.startsWith('zh-')
  )
  const contentLocale = [locale, 'en', ...fallbackLocales].find(
    (key) => banner.translations[key]
  )
  const translation = contentLocale && banner.translations[contentLocale]
  if (!translation) return null

  async function dismiss() {
    setDismissal({ sessionVersion, status: 'pending' })
    try {
      const response = await apiFetch('/api/dashboard-banner/dismiss', {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ revision: banner!.revision }),
      })
      if (useAuthStore.getState().sessionVersion !== sessionVersion) return
      if (!response.ok) throw new Error('dismiss failed')
      setDismissedRevision(banner!.revision)
      setDismissal(null)
    } catch {
      if (useAuthStore.getState().sessionVersion === sessionVersion) {
        setDismissal({ sessionVersion, status: 'error' })
      }
    }
  }

  return (
    <section
      aria-labelledby="dashboard-announcement-title"
      className="border-fl-accent/50 bg-fl-accent/5 relative mb-6 border p-5 pr-14"
    >
      <div className="flex gap-3">
        <Megaphone
          className="text-fl-accent mt-0.5 size-5 shrink-0"
          aria-hidden="true"
        />
        <div className="min-w-0" lang={contentLocale}>
          <h2
            id="dashboard-announcement-title"
            className="text-fl-fg font-mono text-lg font-bold whitespace-pre-wrap"
          >
            {translation.title}
          </h2>
          <p className="text-fl-accent mt-1 font-mono text-xs font-bold tracking-wide whitespace-pre-wrap">
            {translation.subtitle}
          </p>
          <p className="text-fl-muted-1 mt-3 max-w-[70ch] font-sans text-sm leading-relaxed whitespace-pre-wrap">
            {translation.description}
          </p>
          {status === 'error' && (
            <p
              role="alert"
              lang={locale}
              className="text-fl-error mt-3 font-mono text-xs"
            >
              {t('announcementDismissError')}
            </p>
          )}
        </div>
      </div>
      <button
        type="button"
        onClick={dismiss}
        disabled={status === 'pending'}
        aria-label={t('announcementDismiss')}
        className="text-fl-muted-2 hover:text-fl-fg absolute top-3 right-3 inline-flex size-9 items-center justify-center transition-colors disabled:cursor-wait disabled:opacity-40"
      >
        <X className="size-5" aria-hidden="true" />
      </button>
    </section>
  )
}
