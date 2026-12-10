import {
  act,
  cleanup,
  fireEvent,
  render,
  screen,
  within,
} from '@testing-library/react'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import { ConversationSection } from '@/components/settings/ConversationSection'
import { LanguagePreference } from '@/components/settings/LanguagePreference'
import { ProfileSection } from '@/components/settings/ProfileSection'
import { apiFetch } from '@/lib/api'
import { type User, useAuthStore } from '@/store/auth'

const refresh = vi.fn()

vi.mock('@/lib/api', () => ({ apiFetch: vi.fn() }))
vi.mock('next/navigation', () => ({ useRouter: () => ({ refresh }) }))
vi.mock('next-intl', () => ({
  useTranslations: () => (key: string) => key,
  useLocale: () => 'en',
}))

const user: User = {
  id: 1,
  username: 'learner',
  displayName: 'Learner',
  role: 'user',
  ui_locale: 'fi',
  native_language: 'es',
  target_language: 'en-GB',
  conversation_max_duration: 1800,
  conversation_inactivity_timeout: 180,
  conversation_speech_pause: 0,
}
const reload = vi.fn()

function pendingResponse() {
  const { promise, resolve } = Promise.withResolvers<Response>()
  vi.mocked(apiFetch).mockReturnValueOnce(promise)
  return (body: unknown, status = 200) =>
    act(async () => resolve(Response.json(body, { status })))
}

beforeEach(() => {
  vi.resetAllMocks()
  useAuthStore.getState().startSession('first-token')
  useAuthStore.getState().setUser(user)
  vi.stubGlobal('location', { ...window.location, reload, protocol: 'http:' })
  document.cookie = 'NEXT_LOCALE=en; path=/'
  document.cookie = 'LOCALE_DETECTED=; max-age=0; path=/'
})

afterEach(() => {
  cleanup()
  vi.unstubAllGlobals()
})

describe('LanguagePreference', () => {
  it.each([
    ['uiLocale', 'fi', 'uiLocaleHint'],
    ['nativeLanguage', 'es', 'nativeLanguageHint'],
  ] as const)(
    'shows the saved %s and canonical account options',
    (label, value, hint) => {
      render(<LanguagePreference />)
      const select = screen.getByRole('combobox', { name: label })
      expect(select).toHaveValue(value)
      expect(
        within(select)
          .getAllByRole('option')
          .map((option) => option.getAttribute('value'))
      ).toEqual(
        'cs da de en es fi fr hr it ja ko nl pl pt ro ru sv tr zh-Hans zh-Hant'.split(
          ' '
        )
      )
      expect(select).toHaveAccessibleDescription(hint)
    }
  )

  it.each(['zh-Hans', 'zh-Hant', 'ja', 'ko', 'cs'])(
    'saves only native language %s, leaving cookies and the latest profile intact',
    async (native) => {
      const finish = pendingResponse()
      render(<LanguagePreference />)
      fireEvent.change(screen.getByLabelText('nativeLanguage'), {
        target: { value: native },
      })
      fireEvent.click(screen.getByText('saveChanges'))
      expect(apiFetch).toHaveBeenCalledExactlyOnceWith('/api/auth/me', {
        method: 'PATCH',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ native_language: native }),
      })
      const latest = {
        ...user,
        displayName: 'Edited',
        target_language: 'ja-JP',
        marketing_email_opt_in: false,
      }
      act(() => {
        useAuthStore.getState().setTokens('rotated-token')
        useAuthStore.getState().setUser(latest)
      })
      await finish({ ...user, native_language: native })
      expect(useAuthStore.getState().user).toEqual({
        ...latest,
        native_language: native,
      })
      expect(document.cookie).toContain('NEXT_LOCALE=en')
      expect(document.cookie).not.toContain('LOCALE_DETECTED')
      expect(refresh).not.toHaveBeenCalled()
      expect(reload).not.toHaveBeenCalled()
    }
  )

  it.each(['zh-Hant', 'ja', 'ko', 'cs', 'fi', 'en'])(
    'applies %s after confirmation and refreshes only when the rendered locale changes',
    async (locale) => {
      const finish = pendingResponse()
      render(<LanguagePreference />)
      const select = screen.getByLabelText('uiLocale')
      if (locale !== user.ui_locale)
        fireEvent.change(select, { target: { value: locale } })
      fireEvent.click(screen.getByText('saveChanges'))
      expect(apiFetch).toHaveBeenCalledExactlyOnceWith('/api/auth/me', {
        method: 'PATCH',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ ui_locale: locale }),
      })
      expect(document.cookie).not.toContain('LOCALE_DETECTED')
      expect(refresh).not.toHaveBeenCalled()
      await finish({ ...user, ui_locale: locale })
      expect(useAuthStore.getState().user).toEqual({
        ...user,
        ui_locale: locale,
      })
      expect(document.cookie.split('; ')).toContain(`NEXT_LOCALE=${locale}`)
      expect(document.cookie).toContain('LOCALE_DETECTED=1')
      expect(refresh).toHaveBeenCalledTimes(locale === 'en' ? 0 : 1)
      expect(reload).not.toHaveBeenCalled()
    }
  )

  it('saves both selections together and retries an incompletely confirmed response', async () => {
    const finish = pendingResponse()
    render(<LanguagePreference />)
    fireEvent.change(screen.getByLabelText('nativeLanguage'), {
      target: { value: 'cs' },
    })
    fireEvent.change(screen.getByLabelText('uiLocale'), {
      target: { value: 'ja' },
    })
    fireEvent.click(screen.getByText('saveChanges'))
    expect(apiFetch).toHaveBeenCalledExactlyOnceWith('/api/auth/me', {
      method: 'PATCH',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ ui_locale: 'ja', native_language: 'cs' }),
    })
    await finish({ ...user, ui_locale: 'ja' })
    expect(screen.getByRole('alert')).toHaveTextContent('saveFailed')
    expect(screen.getByLabelText('nativeLanguage')).toHaveValue('cs')
    expect(screen.getByLabelText('uiLocale')).toHaveValue('ja')
    expect(useAuthStore.getState().user).toBe(user)
    expect(document.cookie).toContain('NEXT_LOCALE=en')
    expect(refresh).not.toHaveBeenCalled()

    const retry = pendingResponse()
    fireEvent.click(screen.getByText('saveChanges'))
    await retry({ ...user, ui_locale: 'ja', native_language: 'cs' })
    expect(refresh).toHaveBeenCalledOnce()
    expect(reload).not.toHaveBeenCalled()
    expect(useAuthStore.getState().user).toEqual({
      ...user,
      ui_locale: 'ja',
      native_language: 'cs',
    })
  })

  it('does not persist the browser locale when only the native language changes', async () => {
    useAuthStore.getState().setUser({ ...user, ui_locale: null })
    const finish = pendingResponse()
    render(<LanguagePreference />)
    fireEvent.change(screen.getByLabelText('nativeLanguage'), {
      target: { value: 'cs' },
    })
    fireEvent.click(screen.getByText('saveChanges'))
    expect(apiFetch).toHaveBeenCalledExactlyOnceWith('/api/auth/me', {
      method: 'PATCH',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ native_language: 'cs' }),
    })
    await finish({ ...user, native_language: 'cs', ui_locale: null })
    expect(useAuthStore.getState().user?.ui_locale).toBeNull()
    expect(document.cookie).not.toContain('LOCALE_DETECTED')
    expect(refresh).not.toHaveBeenCalled()
  })

  it('preserves the Account draft when an interface save finishes after navigation', async () => {
    const finish = pendingResponse()
    const view = render(<LanguagePreference />)
    fireEvent.change(screen.getByLabelText('uiLocale'), {
      target: { value: 'ja' },
    })
    fireEvent.click(screen.getByText('saveChanges'))
    view.rerender(<ProfileSection />)
    fireEvent.change(screen.getByLabelText('displayName'), {
      target: { value: 'Unsaved name' },
    })
    await finish({ ...user, ui_locale: 'ja' })

    expect(document.cookie.split('; ')).toContain('NEXT_LOCALE=ja')
    expect(document.cookie).toContain('LOCALE_DETECTED=1')
    expect(refresh).toHaveBeenCalledOnce()
    expect(reload).not.toHaveBeenCalled()
    expect(screen.getByLabelText('displayName')).toHaveValue('Unsaved name')
    view.rerender(<LanguagePreference />)
    expect(screen.getByLabelText('uiLocale')).toHaveValue('ja')
    expect(screen.getByLabelText('uiLocale')).toBeEnabled()
    expect(refresh).toHaveBeenCalledOnce()
  })

  it.each([
    [1, 'fi', 500],
    [2, 'fi', 200],
    [1, 'ja', 200],
  ] as const)(
    'rejects an unconfirmed save (%s, %s, %s)',
    async (id, locale, status) => {
      const finish = pendingResponse()
      render(<LanguagePreference />)
      fireEvent.click(screen.getByText('saveChanges'))
      await finish({ id, ui_locale: locale }, status)
      expect(screen.getByRole('alert')).toHaveTextContent('saveFailed')
      expect(useAuthStore.getState().user).toBe(user)
      expect(document.cookie).not.toContain('LOCALE_DETECTED')
      expect(refresh).not.toHaveBeenCalled()
      expect(reload).not.toHaveBeenCalled()
    }
  )

  it('keeps a pending save locked across navigation and ignores a replaced session', async () => {
    const finishOld = pendingResponse()
    const editor = render(<LanguagePreference />)
    fireEvent.click(screen.getByText('saveChanges'))
    editor.unmount()
    render(<LanguagePreference />)
    expect(screen.getByLabelText('uiLocale')).toBeDisabled()
    act(() => {
      useAuthStore.getState().startSession('second-token')
      useAuthStore.getState().setUser({ ...user, ui_locale: 'ja' })
    })
    const finishNew = pendingResponse()
    fireEvent.click(screen.getByText('saveChanges'))
    await finishOld({ ...user })
    expect(screen.getByLabelText('uiLocale')).toBeDisabled()
    expect(useAuthStore.getState().user?.ui_locale).toBe('ja')
    expect(document.cookie).not.toContain('LOCALE_DETECTED')
    expect(refresh).not.toHaveBeenCalled()
    expect(reload).not.toHaveBeenCalled()
    await finishNew({ ...user, ui_locale: 'ja' })
    expect(screen.getByLabelText('uiLocale')).toBeEnabled()
  })

  it('keeps each confirmed preference when Account and Conversation finish later', async () => {
    const finishProfile = pendingResponse()
    const account = render(<ProfileSection />)
    fireEvent.change(screen.getByLabelText('displayName'), {
      target: { value: 'New name' },
    })
    fireEvent.click(screen.getByText('saveChanges'))
    const profilePatch = JSON.parse(
      vi.mocked(apiFetch).mock.calls[0][1]?.body as string
    )
    expect(profilePatch).not.toHaveProperty('native_language')
    expect(profilePatch).not.toHaveProperty('ui_locale')
    account.unmount()

    const conversation = render(<ConversationSection />)
    const preferences = render(<LanguagePreference />)
    const finishConversation = pendingResponse()
    fireEvent.click(within(conversation.container).getByText('min15'))
    fireEvent.click(
      within(conversation.container).getByText('saveConversation')
    )
    const finishLanguages = pendingResponse()
    fireEvent.change(screen.getByLabelText('nativeLanguage'), {
      target: { value: 'cs' },
    })
    fireEvent.change(screen.getByLabelText('uiLocale'), {
      target: { value: 'en' },
    })
    const save = within(preferences.container).getByRole('button')
    fireEvent.click(save)
    expect(save).toBeDisabled()
    fireEvent.click(save)
    expect(apiFetch).toHaveBeenCalledTimes(3)
    await finishLanguages({ ...user, ui_locale: 'en', native_language: 'cs' })
    await finishProfile({
      ...user,
      display_name: 'New name',
      target_language: 'fr-FR',
    })
    await finishConversation({ ...user, conversation_max_duration: 900 })
    expect(useAuthStore.getState().user).toMatchObject({
      displayName: 'New name',
      ui_locale: 'en',
      native_language: 'cs',
      target_language: 'en-GB',
      conversation_max_duration: 900,
    })
    expect(refresh).not.toHaveBeenCalled()
    expect(reload).not.toHaveBeenCalled()
  })
})
