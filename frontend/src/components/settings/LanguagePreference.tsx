'use client'

import { useState } from 'react'
import { useRouter } from 'next/navigation'
import { useLocale, useTranslations } from 'next-intl'
import { apiFetch } from '@/lib/api'
import {
  NATIVE_LANGUAGES,
  SUPPORTED_LOCALES,
  isSupportedLocale,
} from '@/lib/locales'
import { useAuthStore, type LanguagePreferences } from '@/store/auth'

const fields = [
  {
    field: 'ui_locale',
    id: 'interface',
    label: 'uiLocale',
    hint: 'uiLocaleHint',
    options: SUPPORTED_LOCALES,
  },
  {
    field: 'native_language',
    id: 'native-language',
    label: 'nativeLanguage',
    hint: 'nativeLanguageHint',
    options: NATIVE_LANGUAGES,
  },
] as const

export function LanguagePreference() {
  const sessionVersion = useAuthStore((s) => s.sessionVersion)
  const userId = useAuthStore((s) => s.user?.id)
  return <PreferenceEditor key={`${sessionVersion}:${userId}`} />
}

function PreferenceEditor() {
  const t = useTranslations('settings')
  const tLang = useTranslations('languages')
  const locale = useLocale()
  const router = useRouter()
  const user = useAuthStore((s) => s.user)
  const authenticated = useAuthStore((s) => !!s.accessToken)
  const sessionVersion = useAuthStore((s) => s.sessionVersion)
  const pending = useAuthStore((s) => s.languagePreferenceSave)
  const [draft, setDraft] = useState<LanguagePreferences>({})
  const [message, setMessage] = useState<'saved' | 'saveFailed' | null>(null)
  const selected = {
    ui_locale: user?.ui_locale || locale,
    native_language: user?.native_language || 'es',
    ...draft,
    ...pending,
  }
  const changes: LanguagePreferences = {}
  for (const { field } of fields) {
    if (draft[field] !== undefined && draft[field] !== user?.[field]) {
      changes[field] = draft[field]
    }
  }
  // An account can store a UI preference that this browser hasn't applied yet.
  if (
    !changes.native_language &&
    isSupportedLocale(selected.ui_locale) &&
    (selected.ui_locale !== locale || !user?.ui_locale)
  ) {
    changes.ui_locale = selected.ui_locale
  }
  const disabled = !authenticated || !user || pending !== null
  const canSave = !disabled && Object.keys(changes).length > 0

  async function save() {
    const state = useAuthStore.getState()
    if (
      !canSave ||
      !user ||
      !state.accessToken ||
      state.sessionVersion !== sessionVersion ||
      state.user?.id !== user.id ||
      state.languagePreferenceSave !== null
    ) {
      return
    }
    setMessage(null)
    useAuthStore.setState({ languagePreferenceSave: changes })
    try {
      const response = await apiFetch('/api/auth/me', {
        method: 'PATCH',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(changes),
      })
      if (!response.ok) throw new Error()
      const profile = await response.json()
      if (
        profile?.id !== user.id ||
        Object.entries(changes).some(
          ([field, value]) => profile[field] !== value
        )
      ) {
        throw new Error()
      }
      const current = useAuthStore.getState()
      if (
        current.sessionVersion !== sessionVersion ||
        current.user?.id !== user.id ||
        current.languagePreferenceSave !== changes
      ) {
        return
      }
      const preferenceRevisions = { ...current.preferenceRevisions }
      for (const { field } of fields) {
        if (changes[field] !== undefined) preferenceRevisions[field]++
      }
      useAuthStore.setState({
        user: { ...current.user, ...changes },
        preferenceRevisions,
      })
      setDraft({})
      setMessage('saved')
      if (changes.ui_locale) {
        const opts = `path=/; max-age=${60 * 60 * 24 * 365}; SameSite=Lax${window.location.protocol === 'https:' ? '; Secure' : ''}`
        document.cookie = `NEXT_LOCALE=${changes.ui_locale}; ${opts}`
        document.cookie = `LOCALE_DETECTED=1; ${opts}`
        if (changes.ui_locale !== locale) router.refresh()
      }
    } catch {
      setMessage('saveFailed')
    } finally {
      if (useAuthStore.getState().languagePreferenceSave === changes) {
        useAuthStore.setState({ languagePreferenceSave: null })
      }
    }
  }

  return (
    <div className="border-fl-border bg-fl-surface space-y-5 border p-6 font-sans">
      <div className="border-fl-border flex items-center gap-2 border-b pb-4">
        <span aria-hidden="true" className="text-fl-label text-fl-muted-2">
          ●
        </span>
        <h2 className="text-fl-label text-fl-muted-2 tracking-widest uppercase">
          {t('accountLanguages')}
        </h2>
      </div>
      {fields.map(({ field, id, label, hint, options }) => (
        <div key={field} className="space-y-2">
          <label
            htmlFor={id}
            className="text-fl-muted-2 block text-xs tracking-widest uppercase"
          >
            {t(label)}
          </label>
          <select
            id={id}
            value={selected[field]}
            disabled={disabled}
            aria-describedby={`${id}-hint`}
            onChange={(event) => {
              setDraft({ ...draft, [field]: event.target.value })
              setMessage(null)
            }}
            className="bg-fl-bg border-fl-border text-fl-fg focus:border-fl-border-2 w-full border px-4 py-3 text-sm transition-colors focus:outline-none"
          >
            {[...options]
              .sort((a, b) => tLang(a).localeCompare(tLang(b), locale))
              .map((code) => (
                <option key={code} value={code}>
                  {tLang(code)}
                </option>
              ))}
          </select>
          <p id={`${id}-hint`} className="text-fl-muted-2 text-sm">
            {t(hint)}
          </p>
        </div>
      ))}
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
        disabled={!canSave}
        className="bg-fl-accent text-fl-accent-fg hover:bg-fl-accent/90 w-full py-3 text-sm font-bold tracking-widest uppercase transition-colors disabled:opacity-40"
      >
        {t(pending ? 'saving' : 'saveChanges')}
      </button>
    </div>
  )
}
