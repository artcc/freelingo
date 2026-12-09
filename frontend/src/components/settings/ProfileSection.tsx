'use client'

import { useState, useRef } from 'react'
import { useTranslations, useLocale } from 'next-intl'
import { apiFetch } from '@/lib/api'
import { clearAvatarCache } from '@/lib/avatar-cache'
import { mapUser } from '@/lib/mappers'
import { useAuthStore, type User } from '@/store/auth'
import { NATIVE_LANGUAGES, SUPPORTED_LOCALES } from '@/lib/locales'
import { AuthAvatarImage } from '@/components/AuthAvatarImage'

function resizeImage(file: File, maxPx: number): Promise<Blob> {
  return new Promise((resolve, reject) => {
    const img = new Image()
    const url = URL.createObjectURL(file)
    img.onload = () => {
      URL.revokeObjectURL(url)
      let { width, height } = img
      if (width > maxPx || height > maxPx) {
        if (width > height) {
          height = Math.round((height * maxPx) / width)
          width = maxPx
        } else {
          width = Math.round((width * maxPx) / height)
          height = maxPx
        }
      }
      const canvas = document.createElement('canvas')
      canvas.width = width
      canvas.height = height
      canvas.getContext('2d')!.drawImage(img, 0, 0, width, height)
      canvas.toBlob(
        (b) => (b ? resolve(b) : reject(new Error())),
        file.type,
        0.9
      )
    }
    img.onerror = reject
    img.src = url
  })
}

type DraftField =
  | 'displayName'
  | 'email'
  | 'nativeLanguage'
  | 'uiLocale'
  | 'bio'
  | 'password'
  | 'confirmPassword'

type Draft = Partial<Record<DraftField, string>>

function conflictingAvatars(
  initial: string | null,
  local: string | null,
  returned: string | null
) {
  return local !== initial && returned !== initial && returned !== local
}

export function ProfileSection({ title }: { title?: string } = {}) {
  const sessionVersion = useAuthStore((s) => s.sessionVersion)
  const user = useAuthStore((s) => s.user)
  return (
    <ProfileEditor
      key={`${sessionVersion}:${user?.id}`}
      user={user}
      title={title}
    />
  )
}

function ProfileEditor({ title, user }: { title?: string; user: User | null }) {
  const t = useTranslations('settings')
  const tLang = useTranslations('languages')
  const tErrors = useTranslations('errors')
  const currentLocale = useLocale()
  const [draft, setDraft] = useState<Draft>({})
  const editsDuringSave = useRef<Draft | null>(null)
  const displayName = draft.displayName ?? user?.displayName ?? ''
  const email = draft.email ?? user?.email ?? ''
  const nativeLanguage = draft.nativeLanguage ?? (user?.native_language || 'es')
  const uiLocale = draft.uiLocale ?? (user?.ui_locale || currentLocale)
  const bio = draft.bio ?? user?.bio ?? ''
  const password = draft.password ?? ''
  const confirmPassword = draft.confirmPassword ?? ''
  const [message, setMessage] = useState<{
    type: 'ok' | 'err'
    text: string
  } | null>(null)
  const [saving, setSaving] = useState(false)

  const fileInputRef = useRef<HTMLInputElement>(null)
  const [avatarUploading, setAvatarUploading] = useState(false)
  const [avatarError, setAvatarError] = useState<string | null>(null)

  function edit(field: DraftField, value: string) {
    setDraft((current) => ({ ...current, [field]: value }))
    if (editsDuringSave.current) editsDuringSave.current[field] = value
  }

  async function refreshAvatar() {
    setAvatarError(null)
    const controller = new AbortController()
    const unsubscribe = useAuthStore.subscribe((state, previous) => {
      if (
        state.sessionVersion !== previous.sessionVersion ||
        state.user?.id !== previous.user?.id ||
        state.user?.avatar !== previous.user?.avatar
      ) {
        controller.abort()
      }
    })
    try {
      const res = await apiFetch('/api/auth/me', { signal: controller.signal })
      if (!res.ok) throw new Error()
      const fresh = await res.json()
      const { user: latest, setUser } = useAuthStore.getState()
      if (controller.signal.aborted || !latest || fresh.id !== latest.id) return
      if (fresh.avatar !== null && typeof fresh.avatar !== 'string') {
        throw new Error()
      }
      if (latest.avatar !== fresh.avatar) {
        clearAvatarCache()
        setUser({ ...latest, avatar: fresh.avatar })
      }
    } catch {
      if (!controller.signal.aborted) setAvatarError(tErrors('serverError'))
    } finally {
      unsubscribe()
    }
  }

  function applyAvatar(
    sessionVersion: number,
    initial: string | null,
    avatar: string | null
  ) {
    const state = useAuthStore.getState()
    if (
      state.sessionVersion !== sessionVersion ||
      !state.user ||
      state.user.id !== user?.id
    ) {
      return
    }
    const local = state.user.avatar ?? null
    clearAvatarCache()
    state.setUser({ ...state.user, avatar })
    if (conflictingAvatars(initial, local, avatar)) void refreshAvatar()
  }

  async function handleAvatarUpload(e: React.ChangeEvent<HTMLInputElement>) {
    const { sessionVersion, user: initial } = useAuthStore.getState()
    const file = e.target.files?.[0]
    e.target.value = ''
    if (!file) return
    if (!['image/jpeg', 'image/png'].includes(file.type)) {
      setAvatarError(t('avatarTypeError'))
      return
    }
    setAvatarUploading(true)
    setAvatarError(null)
    try {
      const blob = await resizeImage(file, 1024)
      if (useAuthStore.getState().sessionVersion !== sessionVersion) return
      if (blob.size > 2 * 1024 * 1024) {
        setAvatarError(t('avatarSizeError'))
        return
      }
      const form = new FormData()
      form.append('file', blob, file.name)
      const res = await apiFetch('/api/auth/me/avatar', {
        method: 'POST',
        body: form,
      })
      if (!res.ok) throw new Error()
      const updated = await res.json()
      applyAvatar(sessionVersion, initial?.avatar ?? null, updated.avatar)
    } catch {
      setAvatarError(t('saveFailed'))
    } finally {
      setAvatarUploading(false)
    }
  }

  async function handleAvatarRemove() {
    const { sessionVersion, user: initial } = useAuthStore.getState()
    setAvatarUploading(true)
    setAvatarError(null)
    try {
      const res = await apiFetch('/api/auth/me/avatar', { method: 'DELETE' })
      if (!res.ok) throw new Error()
      applyAvatar(sessionVersion, initial?.avatar ?? null, null)
    } catch {
      setAvatarError(t('saveFailed'))
    } finally {
      setAvatarUploading(false)
    }
  }

  async function handleSave() {
    const { sessionVersion, user: userAtSubmit, marketingEmailRevision } =
      useAuthStore.getState()
    if (!userAtSubmit) return
    setSaving(true)
    setMessage(null)
    if (password && password !== confirmPassword) {
      setMessage({ type: 'err', text: t('passwordMismatch') })
      setSaving(false)
      return
    }
    editsDuringSave.current = {}
    try {
      const res = await apiFetch('/api/auth/me', {
        method: 'PATCH',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          display_name: displayName,
          email: email || null,
          native_language: nativeLanguage,
          ui_locale: uiLocale,
          bio: bio || null,
          ...(password ? { password } : {}),
        }),
      })
      if (!res.ok) throw new Error(t('saveFailed'))
      const updated = await res.json()
      const state = useAuthStore.getState()
      if (
        state.sessionVersion !== sessionVersion ||
        !state.user ||
        state.user.id !== userAtSubmit.id ||
        updated.id !== state.user.id
      ) {
        return
      }
      const profile = mapUser(updated, state.user)
      const initial = userAtSubmit.avatar ?? null
      const local = state.user.avatar ?? null
      const returned = profile.avatar ?? null
      if (local !== initial) profile.avatar = local
      state.setUser(profile, marketingEmailRevision)
      setDraft(editsDuringSave.current)
      if (conflictingAvatars(initial, local, returned)) void refreshAvatar()
      setMessage({ type: 'ok', text: t('saved') })

      const opts = `path=/; max-age=${60 * 60 * 24 * 365}; SameSite=Lax${window.location.protocol === 'https:' ? '; Secure' : ''}`
      document.cookie = `NEXT_LOCALE=${uiLocale}; ${opts}`
      document.cookie = `LOCALE_DETECTED=1; ${opts}`
      if (uiLocale !== currentLocale) {
        window.location.reload()
      }
    } catch {
      setMessage({
        type: 'err',
        text: t('saveFailed'),
      })
    } finally {
      editsDuringSave.current = null
      setSaving(false)
    }
  }

  return (
    <div className="border-fl-border bg-fl-surface space-y-5 border p-6">
      <div className="border-fl-border flex items-center gap-2 border-b pb-4">
        <span className="text-fl-label text-fl-muted-2">●</span>
        <span className="text-fl-label text-fl-muted-2 font-mono tracking-widest uppercase">
          {title ?? t('sectionProfile')}
        </span>
      </div>

      {/* Avatar */}
      <div className="flex items-center gap-4">
        <button
          type="button"
          onClick={() => fileInputRef.current?.click()}
          disabled={avatarUploading}
          className="border-fl-border hover:border-fl-border-2 relative h-16 w-16 flex-shrink-0 overflow-hidden rounded-full border transition-colors focus:outline-none disabled:opacity-60"
        >
          {user?.avatar ? (
            <AuthAvatarImage
              avatar={user.avatar}
              alt=""
              width={64}
              height={64}
              className="h-full w-full object-cover"
              fallback={
                <div className="bg-fl-surface-2 flex h-full w-full items-center justify-center">
                  <span className="text-fl-muted-1 font-mono text-xl select-none">
                    {(user?.displayName ||
                      user?.username ||
                      '?')[0].toUpperCase()}
                  </span>
                </div>
              }
            />
          ) : (
            <div className="bg-fl-surface-2 flex h-full w-full items-center justify-center">
              <span className="text-fl-muted-1 font-mono text-xl select-none">
                {(user?.displayName || user?.username || '?')[0].toUpperCase()}
              </span>
            </div>
          )}
          {avatarUploading && (
            <div className="bg-fl-bg/70 absolute inset-0 flex items-center justify-center">
              <span className="text-fl-hint text-fl-muted-2 animate-pulse font-mono">
                ...
              </span>
            </div>
          )}
        </button>
        <div className="space-y-1">
          <button
            type="button"
            onClick={() => fileInputRef.current?.click()}
            disabled={avatarUploading}
            className="text-fl-muted-2 hover:text-fl-fg block font-mono text-xs tracking-widest uppercase transition-colors disabled:opacity-40"
          >
            {avatarUploading ? t('avatarUploading') : t('avatarChange')}
          </button>
          {user?.avatar && !avatarUploading && (
            <button
              type="button"
              onClick={handleAvatarRemove}
              className="text-fl-muted-4 hover:text-fl-error block font-mono text-xs tracking-widest uppercase transition-colors"
            >
              {t('avatarRemove')}
            </button>
          )}
        </div>
        <input
          ref={fileInputRef}
          type="file"
          accept="image/jpeg,image/png"
          className="hidden"
          onChange={handleAvatarUpload}
        />
      </div>
      {avatarError && (
        <div className="border-fl-error/40 text-fl-error border px-4 py-3 font-mono text-xs">
          ✕ {avatarError}
        </div>
      )}

      {[
        {
          name: 'displayName' as const,
          value: displayName,
          type: 'text',
        },
        {
          name: 'email' as const,
          value: email,
          type: 'email',
        },
      ].map((field) => (
        <div key={field.name}>
          <label
            htmlFor={`profile-${field.name}`}
            className="text-fl-muted-2 mb-2 block font-mono text-xs tracking-widest uppercase"
          >
            {t(field.name)}
          </label>
          <input
            id={`profile-${field.name}`}
            type={field.type}
            value={field.value}
            onChange={(e) => edit(field.name, e.target.value)}
            autoCorrect={field.type === 'email' ? 'off' : undefined}
            autoCapitalize={field.type === 'email' ? 'none' : undefined}
            spellCheck={field.type === 'email' ? false : undefined}
            className="bg-fl-bg border-fl-border text-fl-fg focus:border-fl-border-2 w-full border px-4 py-3 font-mono text-sm transition-colors focus:outline-none"
          />
        </div>
      ))}

      <div>
        <label className="text-fl-muted-2 mb-2 block font-mono text-xs tracking-widest uppercase">
          {t('bio')}
        </label>
        <textarea
          value={bio}
          onChange={(e) => edit('bio', e.target.value)}
          rows={3}
          maxLength={500}
          placeholder={t('bioPlaceholder')}
          className="bg-fl-bg border-fl-border text-fl-fg placeholder:text-fl-muted-4 focus:border-fl-border-2 min-h-[74px] w-full resize-y border px-4 py-3 font-mono text-sm transition-colors focus:outline-none"
        />
        <p className="text-fl-hint text-fl-muted-4 mt-1 font-mono">
          {t('bioHint')}
        </p>
      </div>

      <div>
        <label
          htmlFor="profile-native-language"
          className="text-fl-muted-2 mb-2 block font-mono text-xs tracking-widest uppercase"
        >
          {t('nativeLanguage')}
        </label>
        <select
          id="profile-native-language"
          value={nativeLanguage}
          onChange={(e) => edit('nativeLanguage', e.target.value)}
          className="bg-fl-bg border-fl-border text-fl-fg focus:border-fl-border-2 w-full appearance-none border px-4 py-3 font-mono text-sm transition-colors focus:outline-none"
        >
          {[...NATIVE_LANGUAGES]
            .sort((a, b) => tLang(a).localeCompare(tLang(b), currentLocale))
            .map((code) => (
              <option key={code} value={code}>
                {tLang(code)}
              </option>
            ))}
        </select>
      </div>

      <div>
        <label
          htmlFor="profile-ui-locale"
          className="text-fl-muted-2 mb-2 block font-mono text-xs tracking-widest uppercase"
        >
          {t('uiLocale')}
        </label>
        <select
          id="profile-ui-locale"
          value={uiLocale}
          onChange={(e) => edit('uiLocale', e.target.value)}
          className="bg-fl-bg border-fl-border text-fl-fg focus:border-fl-border-2 w-full appearance-none border px-4 py-3 font-mono text-sm transition-colors focus:outline-none"
        >
          {[...SUPPORTED_LOCALES]
            .sort((a, b) => tLang(a).localeCompare(tLang(b), currentLocale))
            .map((code) => (
              <option key={code} value={code}>
                {tLang(code)}
              </option>
            ))}
        </select>
        <p className="text-fl-hint text-fl-muted-4 mt-1 font-mono">
          {t('uiLocaleHint')}
        </p>
      </div>

      <div>
        <label className="text-fl-muted-2 mb-2 block font-mono text-xs tracking-widest uppercase">
          {t('newPassword')}
        </label>
        <input
          type="password"
          value={password}
          onChange={(e) => edit('password', e.target.value)}
          placeholder={t('newPasswordPlaceholder')}
          autoCorrect="off"
          autoCapitalize="none"
          spellCheck={false}
          className="bg-fl-bg border-fl-border text-fl-fg placeholder:text-fl-muted-4 focus:border-fl-border-2 w-full border px-4 py-3 font-mono text-sm transition-colors focus:outline-none"
        />
      </div>

      <div>
        <label className="text-fl-muted-2 mb-2 block font-mono text-xs tracking-widest uppercase">
          {t('confirmPassword')}
        </label>
        <input
          type="password"
          value={confirmPassword}
          onChange={(e) => edit('confirmPassword', e.target.value)}
          placeholder={t('confirmPasswordPlaceholder')}
          disabled={!password}
          autoCorrect="off"
          autoCapitalize="none"
          spellCheck={false}
          className="bg-fl-bg border-fl-border text-fl-fg placeholder:text-fl-muted-4 focus:border-fl-border-2 w-full border px-4 py-3 font-mono text-sm transition-colors focus:outline-none disabled:opacity-30"
        />
      </div>

      {message && (
        <div
          className={`border px-4 py-3 font-mono text-xs ${message.type === 'ok' ? 'border-fl-border text-fl-muted-1' : 'border-fl-error/40 text-fl-error'}`}
        >
          {message.type === 'ok' ? '✓ ' : '✕ '}
          {message.text}
        </div>
      )}

      <button
        onClick={handleSave}
        disabled={saving}
        className="bg-fl-accent text-fl-accent-fg hover:bg-fl-accent/90 w-full py-3 font-mono text-sm font-bold tracking-widest uppercase transition-colors disabled:opacity-40"
      >
        {saving ? t('saving') : t('saveChanges')}
      </button>
    </div>
  )
}
