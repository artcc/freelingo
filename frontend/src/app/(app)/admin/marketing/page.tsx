'use client'

import { useCallback, useEffect, useRef, useState } from 'react'
import { useLocale, useTranslations } from 'next-intl'

import { AdminNav } from '@/components/admin/AdminNav'
import { AdminPageHeader } from '@/components/admin/AdminShell'
import { apiFetch } from '@/lib/api'
import { isSupportedLocale } from '@/lib/locales'
import { useAuthStore } from '@/store/auth'
import { CampaignDelivery } from './CampaignDelivery'
import { MarketingEditor } from './MarketingEditor'
import {
  MarketingRequestError,
  isAudience,
  type Audience,
  type Campaign,
  type Language,
  type RequestMarketing,
} from './marketing'

function MarketingWorkspace({
  userId,
  sessionVersion,
  initialLocale,
}: {
  userId: number
  sessionVersion: number
  initialLocale: Language
}) {
  const t = useTranslations('admin.marketingPanel')
  const common = useTranslations('common')
  const [audience, setAudience] = useState<Audience | null>(null)
  const [audienceError, setAudienceError] = useState(false)
  const [audienceRevision, setAudienceRevision] = useState(0)
  const [campaignId, setCampaignId] = useState<string | null | undefined>(
    undefined
  )
  const [prepared, setPrepared] = useState<Campaign | null>(null)
  const [draftVersion, setDraftVersion] = useState(0)
  const lifetime = useRef<AbortController | null>(null)
  const storageKey = `admin-marketing:${userId}`
  const currentSession = useCallback(() => {
    const state = useAuthStore.getState()
    return (
      state.sessionVersion === sessionVersion &&
      state.user?.id === userId &&
      state.user.role === 'admin'
    )
  }, [sessionVersion, userId])

  useEffect(() => {
    const controller = new AbortController()
    lifetime.current = controller
    let restored: string | null = null
    try {
      restored = sessionStorage.getItem(storageKey)
    } catch {
      // Private browsing may disable storage; the in-memory campaign still works.
    }
    setCampaignId(
      restored && /^[a-zA-Z0-9_-]+$/.test(restored) ? restored : null
    )
    return () => controller.abort()
  }, [storageKey])

  const request = useCallback<RequestMarketing>(
    async (path, method = 'GET', payload) => {
      const signal = lifetime.current?.signal
      function checkSession() {
        if (!signal || signal.aborted || !currentSession()) {
          throw new DOMException('Session changed', 'AbortError')
        }
      }
      checkSession()
      const response = await apiFetch(`/api/admin/marketing${path}`, {
        signal:
          signal && method === 'POST' && path.endsWith('/send')
            ? AbortSignal.any([signal, AbortSignal.timeout(20_000)])
            : signal,
        method,
        cache: 'no-store',
        ...(payload && {
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(payload),
        }),
      })
      checkSession()
      if (!response.ok) throw new MarketingRequestError(response.status)
      if (method === 'DELETE') {
        if (response.status !== 204) throw new Error('Unconfirmed discard')
        return
      }
      const data: unknown = await response.json()
      checkSession()
      return data
    },
    [currentSession]
  )

  useEffect(() => {
    let active = true
    async function loadAudience() {
      setAudienceError(false)
      try {
        const data = await request('/audience')
        if (!isAudience(data)) throw new Error('Invalid audience')
        if (active) setAudience(data)
      } catch {
        if (active) setAudienceError(true)
      }
    }
    void loadAudience()
    return () => {
      active = false
    }
  }, [request, audienceRevision])

  function remember(campaign: Campaign | null) {
    if (lifetime.current?.signal.aborted || !currentSession()) return
    try {
      if (campaign) sessionStorage.setItem(storageKey, campaign.id)
      else sessionStorage.removeItem(storageKey)
    } catch {
      // Storage is best effort; never fall back to persisting content or recipients.
    }
    setPrepared(campaign)
    setCampaignId(campaign?.id ?? null)
    if (campaign) setAudienceRevision((value) => value + 1)
  }

  return (
    <>
      <p className="text-fl-muted-2 text-xs">{t('description')}</p>
      <div className="border-fl-border bg-fl-surface space-y-2 border p-5">
        {audience && (
          <>
            <p className="font-semibold tabular-nums">
              {t('audience', {
                active: audience.opted_in,
                total: audience.total,
              })}
            </p>
            {!audience.email_enabled && (
              <p role="status" className="text-fl-muted-2 text-xs">
                {t('disabled')}
              </p>
            )}
          </>
        )}
        {audienceError && (
          <div className="flex items-center gap-3">
            <p role="alert" className="text-fl-error-fg text-xs">
              {t('error')}
            </p>
            <button
              className="fl-btn-text"
              onClick={() => setAudienceRevision((value) => value + 1)}
            >
              {common('retry')}
            </button>
          </div>
        )}
        {!audience && !audienceError && (
          <p role="status" className="text-fl-muted-2 text-xs">
            {t('loading')}
          </p>
        )}
      </div>
      {(campaignId === null || prepared !== null) && (
        <MarketingEditor
          key={draftVersion}
          initialLocale={initialLocale}
          request={request}
          frozen={prepared !== null}
          canPrepare={audience?.email_enabled === true}
          onPrepared={remember}
        />
      )}
      {campaignId && (
        <CampaignDelivery
          key={campaignId}
          id={campaignId}
          initial={prepared}
          enabled={audience?.email_enabled === true}
          request={request}
          onDiscarded={() => remember(null)}
          onNew={() => {
            remember(null)
            setDraftVersion((version) => version + 1)
          }}
        />
      )}
    </>
  )
}

export default function AdminMarketingPage() {
  const t = useTranslations('admin')
  const locale = useLocale()
  const user = useAuthStore((state) => state.user)
  const version = useAuthStore((state) => state.sessionVersion)
  if (user?.role !== 'admin') return null
  const initialLocale = isSupportedLocale(user.native_language)
    ? user.native_language
    : isSupportedLocale(locale)
      ? locale
      : 'en'

  return (
    <div className="mx-auto max-w-6xl space-y-4 p-6 font-sans text-sm">
      <AdminPageHeader
        title={t('marketingPanel.title')}
        eyebrow={`${t('title')} / ${t('marketing')}`}
      />
      <AdminNav />
      <MarketingWorkspace
        key={`${user.id}:${version}`}
        userId={user.id}
        sessionVersion={version}
        initialLocale={initialLocale}
      />
    </div>
  )
}
