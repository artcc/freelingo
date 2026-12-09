'use client'

import { useId, useState } from 'react'
import { useRouter } from 'next/navigation'
import { useLocale, useTranslations } from 'next-intl'
import { apiFetch } from '@/lib/api'
import { NATIVE_LANGUAGES, SUPPORTED_LOCALES } from '@/lib/locales'
import { useAuthStore, type LanguagePreferenceField } from '@/store/auth'

export function LanguagePreference({
  field,
}: {
  field: LanguagePreferenceField
}) {
  const sessionVersion = useAuthStore((s) => s.sessionVersion)
  const userId = useAuthStore((s) => s.user?.id)
  return (
    <PreferenceEditor
      key={`${sessionVersion}:${userId}:${field}`}
      field={field}
    />
  )
}

function PreferenceEditor({ field }: { field: LanguagePreferenceField }) {
  const t = useTranslations('settings')
  const tLang = useTranslations('languages')
  const locale = useLocale()
  const router = useRouter()
  const id = useId()
  const user = useAuthStore((s) => s.user)
  const authenticated = useAuthStore((s) => !!s.accessToken)
  const sessionVersion = useAuthStore((s) => s.sessionVersion)
  const pending = useAuthStore((s) => s.languagePreferenceSave)
  const [draft, setDraft] = useState<string | null>(null)
  const [message, setMessage] = useState<'saved' | 'saveFailed' | null>(null)
  const isUi = field === 'ui_locale'
  const options = isUi ? SUPPORTED_LOCALES : NATIVE_LANGUAGES
  const selected =
    pending?.field === field
      ? pending.value
      : (draft ?? (user?.[field] || (isUi ? locale : 'es')))
  const disabled = !authenticated || !user || pending !== null

  async function save() {
    const state = useAuthStore.getState()
    if (
      !user ||
      !state.accessToken ||
      state.sessionVersion !== sessionVersion ||
      state.user?.id !== user.id ||
      state.languagePreferenceSave !== null
    ) {
      return
    }
    setMessage(null)
    useAuthStore.setState({
      languagePreferenceSave: { field, value: selected },
    })
    try {
      const response = await apiFetch('/api/auth/me', {
        method: 'PATCH',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ [field]: selected }),
      })
      if (!response.ok) throw new Error()
      const profile = await response.json()
      if (profile?.id !== user.id || profile[field] !== selected) {
        throw new Error()
      }
      const current = useAuthStore.getState()
      if (
        current.sessionVersion !== sessionVersion ||
        current.user?.id !== user.id
      ) {
        return
      }
      useAuthStore.setState({
        user: { ...current.user, [field]: selected },
        preferenceRevisions: {
          ...current.preferenceRevisions,
          [field]: current.preferenceRevisions[field] + 1,
        },
      })
      setDraft(null)
      setMessage('saved')
      if (isUi) {
        const opts = `path=/; max-age=${60 * 60 * 24 * 365}; SameSite=Lax${window.location.protocol === 'https:' ? '; Secure' : ''}`
        document.cookie = `NEXT_LOCALE=${selected}; ${opts}`
        document.cookie = `LOCALE_DETECTED=1; ${opts}`
        if (selected !== locale) router.refresh()
      }
    } catch {
      setMessage('saveFailed')
    } finally {
      const current = useAuthStore.getState()
      if (
        current.sessionVersion === sessionVersion &&
        current.user?.id === user.id
      ) {
        useAuthStore.setState({ languagePreferenceSave: null })
      }
    }
  }

  return (
    <div className="border-fl-border bg-fl-surface space-y-4 border p-6">
      <div className="border-fl-border flex items-center gap-2 border-b pb-4">
        <span aria-hidden="true" className="text-fl-label text-fl-muted-2">
          ●
        </span>
        <label
          htmlFor={id}
          className="text-fl-label text-fl-muted-2 font-mono tracking-widest uppercase"
        >
          {t(isUi ? 'uiLocale' : 'nativeLanguage')}
        </label>
      </div>
      <select
        id={id}
        value={selected}
        disabled={disabled}
        aria-describedby={isUi ? `${id}-hint` : undefined}
        onChange={(event) => {
          setDraft(event.target.value)
          setMessage(null)
        }}
        className="bg-fl-bg border-fl-border text-fl-fg focus:border-fl-border-2 w-full appearance-none border px-4 py-3 font-mono text-sm transition-colors focus:outline-none"
      >
        {[...options]
          .sort((a, b) => tLang(a).localeCompare(tLang(b), locale))
          .map((code) => (
            <option key={code} value={code}>
              {tLang(code)}
            </option>
          ))}
      </select>
      {isUi && (
        <p id={`${id}-hint`} className="text-fl-hint text-fl-muted-4 font-mono">
          {t('uiLocaleHint')}
        </p>
      )}
      {message && (
        <p
          role={message === 'saved' ? 'status' : 'alert'}
          className={
            message === 'saved'
              ? 'text-fl-muted-2 text-sm'
              : 'text-fl-error-fg text-sm'
          }
        >
          {t(message)}
        </p>
      )}
      <button
        type="button"
        onClick={save}
        disabled={disabled}
        className="bg-fl-accent text-fl-accent-fg hover:bg-fl-accent/90 w-full py-3 font-mono text-sm font-bold tracking-widest uppercase transition-colors disabled:opacity-40"
      >
        {t(pending?.field === field ? 'saving' : 'saveChanges')}
      </button>
    </div>
  )
}
