import { act, cleanup, fireEvent, render, screen } from '@testing-library/react'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import { ConversationSection } from '@/components/settings/ConversationSection'
import { MarketingEmailSection } from '@/components/settings/MarketingEmailSection'
import { ProfileSection } from '@/components/settings/ProfileSection'
import { apiFetch } from '@/lib/api'
import { createCheckout } from '@/lib/billing'
import { mapUser } from '@/lib/mappers'
import { useAuthStore } from '@/store/auth'

vi.mock('@/lib/api', () => ({ apiFetch: vi.fn() }))
vi.mock('next-intl', () => ({
  useTranslations: (namespace: string) => (key: string) =>
    `${namespace}.${key}`,
  useLocale: () => 'en',
}))

const profile = {
  id: 1,
  username: 'learner',
  display_name: 'Learner',
  role: 'user',
  conversation_max_duration: 1800,
  conversation_inactivity_timeout: 180,
  marketing_email_opt_in: true,
}

function checkbox() {
  return screen.getByRole('checkbox', {
    name: 'auth.register.marketingEmailOptIn',
  })
}

function pendingResponse() {
  const { promise, resolve } = Promise.withResolvers<Response>()
  vi.mocked(apiFetch).mockReturnValueOnce(promise)
  return (body: unknown, status = 200) =>
    act(async () => resolve(Response.json(body, { status })))
}

beforeEach(() => {
  vi.resetAllMocks()
  useAuthStore.getState().startSession('first-token')
  useAuthStore.getState().setUser(mapUser(profile))
})
afterEach(cleanup)

describe('marketing email settings', () => {
  it('does not present a missing or unauthenticated preference as unchecked', () => {
    useAuthStore
      .getState()
      .setUser(mapUser({ ...profile, marketing_email_opt_in: null }))
    render(<MarketingEmailSection />)
    expect(screen.queryByRole('checkbox')).not.toBeInTheDocument()
    act(() => useAuthStore.getState().setUser(mapUser(profile)))
    expect(checkbox()).toBeChecked()
    act(() => useAuthStore.getState().logout())
    expect(screen.queryByRole('checkbox')).not.toBeInTheDocument()
    expect(apiFetch).not.toHaveBeenCalled()
  })

  it.each([true, false])(
    'saves only the change from %s and preserves pending edits',
    async (initial) => {
      const original = mapUser({ ...profile, marketing_email_opt_in: initial })
      useAuthStore.getState().setUser(original)
      const finish = pendingResponse()
      render(
        <>
          <ProfileSection />
          <ConversationSection />
          <MarketingEmailSection />
        </>
      )
      const name = screen.getByLabelText('settings.displayName')
      fireEvent.change(name, { target: { value: 'Unsaved name' } })
      fireEvent.click(screen.getByText('settings.min15'))
      fireEvent.click(checkbox())

      expect(checkbox()).toHaveProperty('checked', !initial)
      expect(checkbox()).toBeDisabled()
      expect(useAuthStore.getState().user?.marketing_email_opt_in).toBe(initial)
      expect(apiFetch).toHaveBeenCalledExactlyOnceWith('/api/auth/me', {
        method: 'PATCH',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ marketing_email_opt_in: !initial }),
      })

      const updatedUser = { ...original, displayName: 'New profile' }
      act(() => useAuthStore.getState().setUser(updatedUser))
      await finish({ ...profile, marketing_email_opt_in: !initial })
      expect(checkbox()).toBeEnabled()
      expect(checkbox()).toHaveProperty('checked', !initial)
      expect(useAuthStore.getState().user).toEqual({
        ...updatedUser,
        marketing_email_opt_in: !initial,
      })
      expect(name).toHaveValue('Unsaved name')
      const finishConversation = pendingResponse()
      fireEvent.click(screen.getByText('settings.saveConversation'))
      const options = vi.mocked(apiFetch).mock.calls[1][1]
      expect(JSON.parse(options?.body as string)).toMatchObject({
        conversation_max_duration: 900,
      })
      await finishConversation({ ...profile, marketing_email_opt_in: !initial })
    }
  )

  it.each(['settings.saveChanges', 'settings.saveConversation'])(
    'keeps a confirmed preference when an earlier %s response arrives',
    async (saveAction) => {
      render(
        <>
          <ProfileSection />
          <ConversationSection />
          <MarketingEmailSection />
        </>
      )
      const finishEarlier = pendingResponse()
      fireEvent.click(screen.getByText(saveAction))
      const finishMarketing = pendingResponse()
      fireEvent.click(checkbox())
      await finishMarketing({ ...profile, marketing_email_opt_in: false })
      const finishReactivation = pendingResponse()
      fireEvent.click(checkbox())
      await finishReactivation(profile)
      // The other save read the intermediate value, and its response arrived last.
      await finishEarlier({ ...profile, marketing_email_opt_in: false })
      expect(checkbox()).toBeChecked()
      expect(useAuthStore.getState().user?.marketing_email_opt_in).toBe(true)
    }
  )

  it('keeps a confirmed opt-out when a billing profile refresh arrives late', async () => {
    render(<MarketingEmailSection />)
    vi.mocked(apiFetch).mockResolvedValueOnce(
      Response.json({ detail: 'subscription_already_active' }, { status: 409 })
    )
    const finishBilling = pendingResponse()
    const checkout = createCheckout('monthly', new AbortController().signal)
    await vi.waitFor(() => expect(apiFetch).toHaveBeenCalledTimes(2))
    const finishMarketing = pendingResponse()
    fireEvent.click(checkbox())
    await finishMarketing({ ...profile, marketing_email_opt_in: false })
    await finishBilling({ ...profile, subscription_status: 'active' })
    await expect(checkout).resolves.toBeNull()
    expect(checkbox()).not.toBeChecked()
    expect(useAuthStore.getState().user?.subscription_status).toBe('active')
  })

  it.each([
    { status: 500, body: {} },
    { status: 200, body: { id: 1, marketing_email_opt_in: true } },
    { status: 200, body: { id: 2, marketing_email_opt_in: false } },
    { status: 200, body: { id: 1, marketing_email_opt_in: 'false' } },
  ])(
    'restores the confirmed choice after an unsuccessful confirmation: $body',
    async ({ status, body }) => {
      const finish = pendingResponse()
      render(<MarketingEmailSection />)
      fireEvent.click(checkbox())
      expect(checkbox()).not.toBeChecked()
      await finish(body, status)
      expect(screen.getByRole('alert')).toHaveTextContent('settings.saveFailed')
      expect(checkbox()).toBeChecked()
      expect(checkbox()).toBeEnabled()
      expect(useAuthStore.getState().user?.marketing_email_opt_in).toBe(true)
    }
  )

  it('locks the change across navigation and ignores responses after a new login to the same account', async () => {
    const finishFirst = pendingResponse()
    const first = render(<MarketingEmailSection />)
    fireEvent.click(checkbox())
    first.unmount()
    render(<MarketingEmailSection />)
    expect(checkbox()).toBeDisabled()
    act(() => {
      useAuthStore.getState().startSession('second-token')
      useAuthStore.getState().setUser(mapUser(profile))
    })
    const finishSecond = pendingResponse()
    fireEvent.click(checkbox())
    await finishFirst({ ...profile, marketing_email_opt_in: false })
    expect(checkbox()).toBeDisabled()
    expect(useAuthStore.getState().user?.marketing_email_opt_in).toBe(true)
    await finishSecond({ ...profile, marketing_email_opt_in: false })
    expect(checkbox()).toBeEnabled()
    expect(checkbox()).not.toBeChecked()
  })
})
