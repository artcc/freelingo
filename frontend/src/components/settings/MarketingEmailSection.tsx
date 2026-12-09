'use client'

import { useId } from 'react'
import { useTranslations } from 'next-intl'
import { apiFetch } from '@/lib/api'
import { type MarketingEmailRequest, useAuthStore } from '@/store/auth'

async function readPreference(response: Response, userId: number) {
  if (!response.ok) throw new Error('Profile request failed')
  const profile = await response.json()
  const value: unknown = profile?.marketing_email_opt_in
  if (profile?.id !== userId || typeof value !== 'boolean') {
    throw new Error('Unconfirmed marketing preference')
  }
  return value
}

export function MarketingEmailSection() {
  const t = useTranslations('settings')
  const tRegister = useTranslations('auth.register')
  const tCommon = useTranslations('common')
  const hintId = useId()
  const sessionVersion = useAuthStore((s) => s.sessionVersion)
  const authenticated = useAuthStore((s) => !!s.accessToken)
  const user = useAuthStore((s) => s.user)
  const save = useAuthStore((s) => s.marketingEmailSave)
  const request = save && save !== 'failed' ? save : null
  const userId = user?.id

  function currentSession() {
    const state = useAuthStore.getState()
    if (
      state.accessToken &&
      state.sessionVersion === sessionVersion &&
      state.user &&
      state.user.id === userId
    ) {
      return state
    }
  }

  function confirm(active: MarketingEmailRequest, value: boolean) {
    const state = currentSession()
    if (!state?.user || state.marketingEmailSave !== active) return
    useAuthStore.setState({
      user: { ...state.user, marketing_email_opt_in: value },
      marketingEmailSave: value === active.requested ? null : 'failed',
      preferenceRevisions: {
        ...state.preferenceRevisions,
        marketing_email_opt_in:
          state.preferenceRevisions.marketing_email_opt_in + 1,
      },
    })
  }

  async function reconcile(previous: MarketingEmailRequest) {
    if (
      userId === undefined ||
      currentSession()?.marketingEmailSave !== previous
    ) {
      return
    }
    const checking: MarketingEmailRequest = {
      phase: 'checking',
      requested: previous.requested,
    }
    useAuthStore.setState({ marketingEmailSave: checking })
    try {
      const response = await apiFetch('/api/auth/me', {
        method: 'GET',
        cache: 'no-store',
      })
      confirm(checking, await readPreference(response, userId))
    } catch {
      if (currentSession()?.marketingEmailSave === checking) {
        useAuthStore.setState({
          marketingEmailSave: { ...checking, phase: 'unknown' },
        })
      }
    }
  }

  async function changePreference(optIn: boolean) {
    const state = currentSession()
    if (
      userId === undefined ||
      typeof state?.user?.marketing_email_opt_in !== 'boolean' ||
      (state.marketingEmailSave !== null &&
        state.marketingEmailSave !== 'failed')
    ) {
      return
    }
    const saving = { phase: 'saving', requested: optIn } as const
    useAuthStore.setState({ marketingEmailSave: saving })
    try {
      const response = await apiFetch('/api/auth/me', {
        method: 'PATCH',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ marketing_email_opt_in: optIn }),
      })
      if (
        response.status >= 400 &&
        response.status < 500 &&
        response.status !== 408
      ) {
        if (currentSession()?.marketingEmailSave === saving) {
          useAuthStore.setState({ marketingEmailSave: 'failed' })
        }
        return
      }
      const value = await readPreference(response, userId)
      if (value === optIn) {
        confirm(saving, value)
        return
      }
    } catch {
      // The write may have committed even if its response could not be read.
    }
    await reconcile(saving)
  }

  return (
    <div className="border-fl-border bg-fl-surface border p-6">
      <div className="border-fl-border mb-4 flex items-center gap-2 border-b pb-4">
        <span aria-hidden="true" className="text-fl-label text-fl-muted-2">
          ●
        </span>
        <h3 className="text-fl-label text-fl-muted-2 font-mono tracking-widest uppercase">
          {t('marketingEmailTitle')}
        </h3>
      </div>
      {request?.phase === 'unknown' ? (
        <div>
          <p role="alert" className="text-fl-error-fg text-sm">
            {t('marketingEmailUnknown')}
          </p>
          <button
            type="button"
            className="text-fl-accent mt-2 text-sm underline"
            onClick={() => void reconcile(request)}
          >
            {tCommon('retry')}
          </button>
        </div>
      ) : request?.phase === 'checking' ? (
        <p role="status" className="text-fl-muted-2 text-sm">
          {tCommon('checking')}
        </p>
      ) : authenticated && typeof user?.marketing_email_opt_in === 'boolean' ? (
        <label className="text-fl-fg flex items-start gap-3 text-sm">
          <input
            type="checkbox"
            checked={request?.requested ?? user.marketing_email_opt_in}
            disabled={request?.phase === 'saving'}
            aria-busy={request?.phase === 'saving'}
            aria-describedby={hintId}
            onChange={(event) => void changePreference(event.target.checked)}
            className="accent-fl-accent mt-0.5 size-4 shrink-0"
          />
          {tRegister('marketingEmailOptIn')}
        </label>
      ) : (
        <p role="status" className="text-fl-muted-2 text-sm">
          {user ? tCommon('errorMessage') : tCommon('loading')}
        </p>
      )}
      <p id={hintId} className="text-fl-muted-2 mt-2 text-sm">
        {t('marketingEmailHint')}
      </p>
      {request?.phase === 'saving' && (
        <p role="status" className="text-fl-muted-2 mt-2 text-sm">
          {t('saving')}
        </p>
      )}
      {save === 'failed' && (
        <p role="alert" className="text-fl-error-fg mt-2 text-sm">
          {t('saveFailed')}
        </p>
      )}
    </div>
  )
}
