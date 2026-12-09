'use client'

import { useId } from 'react'
import { useTranslations } from 'next-intl'
import { apiFetch } from '@/lib/api'
import { useAuthStore } from '@/store/auth'

export function MarketingEmailSection() {
  const t = useTranslations('settings')
  const tRegister = useTranslations('auth.register')
  const tCommon = useTranslations('common')
  const hintId = useId()
  const sessionVersion = useAuthStore((s) => s.sessionVersion)
  const authenticated = useAuthStore((s) => !!s.accessToken)
  const user = useAuthStore((s) => s.user)
  const save = useAuthStore((s) => s.marketingEmailSave)
  const pending = typeof save === 'boolean'

  async function changePreference(optIn: boolean) {
    const state = useAuthStore.getState()
    if (
      !state.accessToken ||
      state.sessionVersion !== sessionVersion ||
      state.user?.id !== user?.id ||
      typeof state.user?.marketing_email_opt_in !== 'boolean' ||
      typeof state.marketingEmailSave === 'boolean'
    ) {
      return
    }

    useAuthStore.setState({ marketingEmailSave: optIn })
    try {
      const response = await apiFetch('/api/auth/me', {
        method: 'PATCH',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ marketing_email_opt_in: optIn }),
      })
      if (!response.ok) throw new Error()
      const profile = await response.json()
      if (
        profile?.id !== state.user.id ||
        typeof profile.marketing_email_opt_in !== 'boolean'
      ) {
        throw new Error()
      }

      const current = useAuthStore.getState()
      if (
        current.sessionVersion !== sessionVersion ||
        current.user?.id !== state.user.id
      ) {
        return
      }
      useAuthStore.setState({
        user: {
          ...current.user,
          marketing_email_opt_in: profile.marketing_email_opt_in,
        },
        marketingEmailSave:
          profile.marketing_email_opt_in === optIn ? null : 'failed',
        preferenceRevisions: {
          ...current.preferenceRevisions,
          marketing_email_opt_in:
            current.preferenceRevisions.marketing_email_opt_in + 1,
        },
      })
    } catch {
      const current = useAuthStore.getState()
      if (
        current.sessionVersion === sessionVersion &&
        current.user?.id === state.user.id
      ) {
        useAuthStore.setState({ marketingEmailSave: 'failed' })
      }
    }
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
      {authenticated && typeof user?.marketing_email_opt_in === 'boolean' ? (
        <label className="text-fl-fg flex items-start gap-3 text-sm">
          <input
            type="checkbox"
            checked={pending ? save : user.marketing_email_opt_in}
            disabled={pending}
            aria-busy={pending}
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
      {pending && (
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
