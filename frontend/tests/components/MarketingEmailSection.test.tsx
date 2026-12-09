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

  it('keeps the confirmed value on an explicit rejection without reloading', async () => {
    const finish = pendingResponse()
    render(<MarketingEmailSection />)
    fireEvent.click(checkbox())
    await finish({}, 422)
    expect(screen.getByRole('alert')).toHaveTextContent('settings.saveFailed')
    expect(checkbox()).toBeChecked()
    expect(checkbox()).toBeEnabled()
    expect(apiFetch).toHaveBeenCalledTimes(1)
  })

  it.each([
    { status: 500, body: {} },
    { status: 200, body: { id: 1, marketing_email_opt_in: true } },
    { status: 200, body: { id: 2, marketing_email_opt_in: false } },
    { status: 200, body: { id: 1, marketing_email_opt_in: 'false' } },
  ])(
    'reads the actual value after an ambiguous PATCH: $status $body',
    async ({ status, body }) => {
      const finish = pendingResponse()
      const finishRead = pendingResponse()
      render(<MarketingEmailSection />)
      fireEvent.click(checkbox())
      expect(checkbox()).not.toBeChecked()
      await finish(body, status)
      expect(apiFetch).toHaveBeenLastCalledWith('/api/auth/me', {
        method: 'GET',
        cache: 'no-store',
      })
      expect(screen.queryByRole('checkbox')).not.toBeInTheDocument()
      await finishRead(profile)
      expect(screen.getByRole('alert')).toHaveTextContent('settings.saveFailed')
      expect(checkbox()).toBeChecked()
      expect(checkbox()).toBeEnabled()
      expect(useAuthStore.getState().user?.marketing_email_opt_in).toBe(true)
    }
  )

  it('recovers a committed opt-out after the PATCH response is lost, merging only that field', async () => {
    vi.mocked(apiFetch).mockRejectedValueOnce(new TypeError('Network error'))
    const finishRead = pendingResponse()
    render(<MarketingEmailSection />)
    fireEvent.click(checkbox())
    await screen.findByText('common.checking')
    const updatedUser = { ...mapUser(profile), displayName: 'New name' }
    act(() => useAuthStore.getState().setUser(updatedUser))
    await finishRead({ ...profile, marketing_email_opt_in: false })
    expect(checkbox()).not.toBeChecked()
    expect(checkbox()).toBeEnabled()
    expect(screen.queryByRole('alert')).not.toBeInTheDocument()
    expect(useAuthStore.getState().user).toEqual({
      ...updatedUser,
      marketing_email_opt_in: false,
    })
    const methods = vi
      .mocked(apiFetch)
      .mock.calls.map(([, opts]) => opts?.method)
    expect(methods).toEqual(['PATCH', 'GET'])
  })

  it.each([
    { status: 503, body: {} },
    { status: 200, body: { ...profile, id: 2 } },
    { status: 200, body: { ...profile, marketing_email_opt_in: null } },
  ])(
    'keeps an unknown preference across remount and retries only the GET: $status $body',
    async ({ status, body }) => {
      vi.mocked(apiFetch).mockRejectedValueOnce(new TypeError('Network error'))
      const finishRead = pendingResponse()
      const first = render(<MarketingEmailSection />)
      fireEvent.click(checkbox())
      await screen.findByText('common.checking')
      await finishRead(body, status)
      first.unmount()
      render(<MarketingEmailSection />)
      expect(screen.getByRole('alert')).toHaveTextContent(
        'settings.marketingEmailUnknown'
      )
      expect(screen.queryByRole('checkbox')).not.toBeInTheDocument()
      const retry = pendingResponse()
      fireEvent.click(screen.getByRole('button', { name: 'common.retry' }))
      expect(screen.queryByRole('checkbox')).not.toBeInTheDocument()
      expect(screen.queryByRole('button')).not.toBeInTheDocument()
      await retry({ ...profile, marketing_email_opt_in: false })
      expect(checkbox()).not.toBeChecked()
      expect(checkbox()).toBeEnabled()
      expect(screen.queryByRole('alert')).not.toBeInTheDocument()
      const methods = vi
        .mocked(apiFetch)
        .mock.calls.map(([, opts]) => opts?.method)
      expect(methods).toEqual(['PATCH', 'GET', 'GET'])
    }
  )

  it('does not reconcile a lost PATCH using a new login to the same account', async () => {
    const lost = Promise.withResolvers<Response>()
    vi.mocked(apiFetch).mockReturnValueOnce(lost.promise)
    render(<MarketingEmailSection />)
    fireEvent.click(checkbox())
    act(() => {
      useAuthStore.getState().startSession('second-token')
      useAuthStore.getState().setUser(mapUser(profile))
    })
    await act(async () => lost.reject(new TypeError('Network error')))
    expect(apiFetch).toHaveBeenCalledTimes(1)
    expect(checkbox()).toBeChecked()
    expect(checkbox()).toBeEnabled()
    expect(screen.queryByRole('alert')).not.toBeInTheDocument()
  })

  it('ignores a reconciliation that completes after a new login to the same account', async () => {
    vi.mocked(apiFetch).mockRejectedValueOnce(new TypeError('Network error'))
    const finishRead = pendingResponse()
    render(<MarketingEmailSection />)
    fireEvent.click(checkbox())
    await screen.findByText('common.checking')
    act(() => {
      useAuthStore.getState().startSession('second-token')
      useAuthStore.getState().setUser(mapUser(profile))
    })
    const finishSecond = pendingResponse()
    fireEvent.click(checkbox())
    await finishRead({ ...profile, marketing_email_opt_in: false })
    expect(checkbox()).toBeDisabled()
    expect(useAuthStore.getState().user?.marketing_email_opt_in).toBe(true)
    await finishSecond({ ...profile, marketing_email_opt_in: false })
    expect(checkbox()).toBeEnabled()
    expect(checkbox()).not.toBeChecked()
  })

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
