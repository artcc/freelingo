import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import {
  act,
  cleanup,
  fireEvent,
  render,
  renderHook,
  screen,
} from '@testing-library/react'
import React from 'react'

vi.mock('next-intl', () => ({
  useTranslations: () => (key: string, values?: { days?: number }) =>
    values?.days === undefined ? key : `${key}:${values.days}`,
}))

vi.mock('next/link', () => ({
  default: ({
    href,
    children,
    ...props
  }: React.AnchorHTMLAttributes<HTMLAnchorElement>) => (
    <a href={href} {...props}>
      {children}
    </a>
  ),
}))

const { mockApiFetch } = vi.hoisted(() => ({ mockApiFetch: vi.fn() }))
vi.mock('@/lib/api', () => ({ apiFetch: mockApiFetch }))

import { FreemiumQuotaBanner } from '@/components/billing/FreemiumQuotaBanner'
import { QuotaWithOffer } from '@/components/billing/LastFreeOffer'
import { useTrialStatus } from '@/hooks/useTrialStatus'
import { useFreemiumStatusRefresh } from '@/hooks/useFreemiumStatusRefresh'
import { isSubscribed, useAuthStore, type User } from '@/store/auth'
import { useConfigStore } from '@/store/config'
import { useFreemiumStore } from '@/store/freemium'

const DAY_MS = 86_400_000
const user: User = {
  id: 1,
  username: 'learner',
  displayName: 'Learner',
  role: 'user',
  conversation_max_duration: 900,
  conversation_inactivity_timeout: 60,
  subscription_status: 'none',
}
const status = {
  trial_active: false,
  trial_ends_at: null,
  chat_remaining: 0,
  chat_limit: 5,
  lessons_remaining: 0,
  lessons_limit: 3,
  listening_remaining: 0,
  listening_limit: 3,
  reading_remaining: 0,
  reading_limit: 3,
  games_remaining: 0,
  games_limit: 3,
  voice_remaining_seconds: 0,
  voice_limit_seconds: 300,
}

beforeEach(() => {
  vi.useFakeTimers()
  vi.setSystemTime('2026-11-15T12:00:00Z')
  mockApiFetch.mockReset()
  mockApiFetch.mockResolvedValue({ ok: true, json: async () => status })
  useAuthStore.getState().startSession('token')
  useAuthStore.getState().setUser(user)
  useConfigStore.setState({
    stripeEnabled: true,
    freemiumTrialEnabled: true,
    loaded: true,
  })
  useFreemiumStore.setState({ status, loaded: true, lastFetch: Date.now() })
})

afterEach(() => {
  cleanup()
  vi.unstubAllGlobals()
  vi.useRealTimers()
})

describe('billing trial lifecycle', () => {
  const last = { ...status, reading_remaining: 1, reading_limit: 1 }
  const offer = () => screen.queryByRole('link', { name: 'viewPremium' })

  it.each([
    'active',
    'trialing',
    'incomplete',
    'unpaid',
    'past_due',
    'paused',
    undefined,
  ] as const)(
    'suppresses last-use invitations for %s',
    (subscription_status) => {
      useAuthStore.getState().setUser({ ...user, subscription_status })
      useFreemiumStore.setState({ status: last })
      render(<QuotaWithOffer feature="reading" available />)
      expect(offer()).toBeNull()
      expect(screen.queryByText('freeLimit')).toBeNull()
    }
  )

  it('requires verified access, trial and quota and reacts to each change', async () => {
    useFreemiumStore.setState({ status: last })
    render(<QuotaWithOffer feature="reading" available />)
    expect(offer()).toBeVisible()
    act(() => useConfigStore.setState({ loaded: false }))
    expect(offer()).toBeNull()
    act(() => useConfigStore.setState({ loaded: true, stripeEnabled: false }))
    expect(offer()).toBeNull()
    act(() => {
      useConfigStore.setState({ stripeEnabled: true })
      useAuthStore.getState().setUser({
        ...user,
        freemium_trial_ends_at: new Date(Date.now() + DAY_MS).toISOString(),
      })
    })
    expect(offer()).toBeNull()
    act(() => useAuthStore.getState().setUser(user))
    for (const snapshot of [
      { ...last, trial_active: true },
      { ...last, reading_limit: 0 },
      { ...last, reading_remaining: 2, reading_limit: 10 },
      { ...last, reading_remaining: 0 },
      null,
    ]) {
      act(() => useFreemiumStore.setState({ status: snapshot }))
      expect(offer()).toBeNull()
    }
    act(() => useFreemiumStore.setState({ status: last }))
    expect(offer()).toBeVisible()
    mockApiFetch.mockResolvedValueOnce({ ok: false })
    await act(() => useFreemiumStore.getState().fetchStatus(true))
    expect(offer()).toBeNull()
  })

  it.each(['none', 'active', 'incomplete', 'error'])(
    'refreshes once on return from plans: %s',
    async (result) => {
      useFreemiumStore.setState({ status: last })
      mockApiFetch.mockImplementation(async (url: string) => ({
        ok: url !== '/api/auth/me' || result !== 'error',
        json: async () =>
          url === '/api/auth/me'
            ? {
                id: user.id,
                subscription_status: result,
                target_language: 'fr-FR',
              }
            : last,
      }))
      renderHook(() => useFreemiumStatusRefresh(true))
      render(<QuotaWithOffer feature="reading" available />)
      const link = screen.getByRole('link', { name: 'viewPremium' })
      expect(link).toHaveAttribute('href', `/settings/plan#account=${user.id}`)
      expect(link).toHaveAttribute('target', '_blank')
      expect(link).toHaveAccessibleDescription('lastFree.newTab')
      fireEvent.click(link)
      expect(mockApiFetch).not.toHaveBeenCalled()
      await act(async () => {
        fireEvent(document, new Event('visibilitychange'))
        fireEvent(window, new Event('focus'))
      })
      expect(mockApiFetch.mock.calls.map(([url]) => url).sort()).toEqual([
        '/api/auth/me',
        '/api/freemium/status',
      ])
      expect(useAuthStore.getState().user?.target_language).toBeUndefined()
      expect(useAuthStore.getState().user?.subscription_status).toBe(
        result === 'error' ? 'none' : result
      )
      expect(!!offer()).toBe(result === 'none')
      if (result === 'error') {
        mockApiFetch.mockImplementation(async (url: string) => ({
          ok: true,
          json: async () => (url === '/api/auth/me' ? user : last),
        }))
        await act(async () => {
          fireEvent(window, new Event('focus'))
        })
        expect(offer()).toBeVisible()
      }
    }
  )

  it('rechecks the same account after returning before checkout completes', async () => {
    const channel = { onmessage: vi.fn(), close: vi.fn() }
    const open = vi.fn(function () {
      return channel
    })
    vi.stubGlobal('BroadcastChannel', open)
    useFreemiumStore.setState({ status: last })
    let active = false
    mockApiFetch.mockImplementation(async (url: string) => ({
      ok: true,
      json: async () =>
        url === '/api/auth/me'
          ? { id: user.id, subscription_status: active ? 'active' : 'none' }
          : last,
    }))
    renderHook(() => useFreemiumStatusRefresh(true))
    render(<QuotaWithOffer feature="reading" available />)
    expect(open).toHaveBeenCalledWith('fl-billing-1')
    fireEvent.click(offer()!)
    await act(async () => {
      fireEvent.focus(window)
    })
    expect(offer()).toBeVisible()
    expect(mockApiFetch).toHaveBeenCalledTimes(2)
    active = true
    await act(async () => {
      channel.onmessage({ data: 'refresh' })
      expect(useAuthStore.getState().user?.subscription_status).toBe('none')
    })
    expect(mockApiFetch).toHaveBeenCalledTimes(4)
    expect(useAuthStore.getState().user?.subscription_status).toBe('active')
    expect(offer()).toBeNull()
    expect(channel.close).toHaveBeenCalledOnce()
  })

  it.each(['checkout', 'session'])(
    'ignores a delayed profile after a newer %s',
    async (change) => {
      const channel = { onmessage: vi.fn(), close: vi.fn() }
      vi.stubGlobal(
        'BroadcastChannel',
        vi.fn(function () {
          return channel
        })
      )
      const earlier = Promise.withResolvers<Response>()
      useFreemiumStore.setState({ status: last, planVisit: 'opened' })
      mockApiFetch
        .mockResolvedValueOnce(Response.json(last))
        .mockReturnValueOnce(earlier.promise)
        .mockResolvedValueOnce(Response.json(last))
        .mockResolvedValueOnce(
          Response.json({ ...user, subscription_status: 'active' })
        )
      renderHook(() => useFreemiumStatusRefresh(true))
      await act(async () => {
        fireEvent.focus(window)
      })
      expect(useFreemiumStore.getState().planVisit).toBe('checking')
      await act(async () => {
        if (change === 'checkout') channel.onmessage({ data: 'refresh' })
        else {
          useAuthStore.getState().startSession('new-session')
          useAuthStore.getState().setUser({ ...user, id: 2 })
        }
      })
      const current = useAuthStore.getState().user
      expect(current?.subscription_status).toBe(
        change === 'checkout' ? 'active' : 'none'
      )
      await act(async () =>
        earlier.resolve(
          Response.json({ ...user, subscription_status: 'paused' })
        )
      )
      expect(useAuthStore.getState().user).toBe(current)
      expect(useFreemiumStore.getState().planVisit).toBe('idle')
    }
  )

  it('retries a failed profile while an older quota read is pending', async () => {
    useFreemiumStore.setState({ status: last, planVisit: 'opened' })
    const quota = Promise.withResolvers<Response>()
    mockApiFetch
      .mockReturnValueOnce(quota.promise)
      .mockResolvedValueOnce({ ok: false })
      .mockResolvedValueOnce({ ok: true, json: async () => last })
      .mockResolvedValueOnce({ ok: true, json: async () => user })
    renderHook(() => useFreemiumStatusRefresh(true))
    await act(async () => {
      fireEvent.focus(window)
    })
    expect(useFreemiumStore.getState().planVisit).toBe('failed')
    await act(async () => {
      fireEvent.focus(window)
    })
    expect(useFreemiumStore.getState().planVisit).toBe('idle')
    await act(async () => quota.resolve(Response.json(status)))
    expect(useFreemiumStore.getState().status).toBe(last)
  })

  it('honors a hidden UTC reset during a pending plan check', async () => {
    vi.setSystemTime('2026-11-15T23:59:59.500Z')
    useFreemiumStore.setState({
      status: last,
      lastFetch: Date.now(),
      planVisit: 'opened',
    })
    const visibility = vi.spyOn(document, 'visibilityState', 'get')
    const profile = Promise.withResolvers<Response>()
    mockApiFetch
      .mockResolvedValueOnce({ ok: true, json: async () => last })
      .mockReturnValueOnce(profile.promise)
      .mockResolvedValueOnce({
        ok: true,
        json: async () => ({ ...last, reading_remaining: 3, reading_limit: 3 }),
      })
    renderHook(() => useFreemiumStatusRefresh(true))
    await act(async () => {
      fireEvent.focus(window)
    })
    visibility.mockReturnValue('hidden')
    await act(() => vi.advanceTimersByTimeAsync(500))
    expect(mockApiFetch).toHaveBeenCalledTimes(2)
    visibility.mockReturnValue('visible')
    await act(async () => {
      fireEvent(document, new Event('visibilitychange'))
    })
    await act(async () => profile.resolve(Response.json(user)))
    expect(mockApiFetch).toHaveBeenCalledTimes(3)
    expect(useFreemiumStore.getState().status?.reading_remaining).toBe(3)
    visibility.mockRestore()
  })

  it.each(['2026-11-15', '2026-11-17'])(
    'removes last-use notices when the UTC quota renews after %s',
    async (date) => {
      vi.setSystemTime(`${date}T23:59:59.500Z`)
      const weekly = date === '2026-11-15'
      useFreemiumStore.setState({
        status: { ...last, games_remaining: 1 },
        lastFetch: Date.now(),
      })
      mockApiFetch.mockResolvedValueOnce({
        ok: true,
        json: async () => ({
          ...last,
          games_remaining: 3,
          reading_remaining: weekly ? 3 : 1,
          reading_limit: 3,
        }),
      })
      renderHook(() => useFreemiumStatusRefresh(true))
      render(
        <>
          <QuotaWithOffer feature="games" available />
          <QuotaWithOffer feature="reading" available />
        </>
      )
      expect(screen.getAllByRole('link', { name: 'viewPremium' })).toHaveLength(
        2
      )
      await act(() => vi.advanceTimersByTimeAsync(500))
      expect(screen.queryByText('lastFree.games')).toBeNull()
      expect(!!screen.queryByText('lastFree.exercise')).toBe(!weekly)
      expect(mockApiFetch).toHaveBeenCalledTimes(1)
    }
  )

  it('links the low-quota upgrade action to the plan only while Stripe is enabled', () => {
    render(<FreemiumQuotaBanner feature="chat" />)
    expect(screen.getByRole('link', { name: 'freeLimit' })).toHaveAttribute(
      'href',
      '/settings/plan'
    )
    act(() => useConfigStore.setState({ stripeEnabled: false }))
    expect(screen.queryByRole('link')).toBeNull()
  })

  it('warns on the last of three free uses, before exhaustion', () => {
    useFreemiumStore.setState({
      status: { ...status, lessons_remaining: 1, lessons_limit: 3 },
    })
    render(<FreemiumQuotaBanner feature="lessons" />)
    expect(screen.getByRole('link', { name: 'freeLimit' })).toHaveAttribute(
      'href',
      '/settings/plan'
    )
    expect(screen.getByText('dailyReset')).toBeInTheDocument()
    act(() =>
      useFreemiumStore.setState({
        status: { ...status, lessons_remaining: 2, lessons_limit: 3 },
      })
    )
    expect(
      screen.queryByRole('link', { name: 'freeLimit' })
    ).not.toBeInTheDocument()
  })

  it('makes trial and Premium-only labels actionable without inventing a reset', () => {
    useFreemiumStore.setState({
      status: { ...status, lessons_limit: 0 },
    })
    render(<FreemiumQuotaBanner feature="lessons" />)
    expect(
      screen.getByRole('link', { name: 'requiresSubscription' })
    ).toHaveAttribute('href', '/settings/plan')
    expect(screen.queryByText('dailyReset')).not.toBeInTheDocument()
    act(() =>
      useAuthStore.getState().setUser({
        ...user,
        freemium_trial_ends_at: '2026-11-20T12:00:00Z',
      })
    )
    expect(
      screen.getByRole('link', { name: 'trialUnlimited' })
    ).toHaveAttribute('href', '/settings/plan')
  })

  it('updates remaining days and removes trial access exactly at expiry', () => {
    useAuthStore.getState().setUser({
      ...user,
      freemium_trial_ends_at: new Date(
        Date.now() + DAY_MS + 1_000
      ).toISOString(),
    })
    render(<FreemiumQuotaBanner feature="chat" />)
    expect(screen.getByText('★ trialDaysLeft:2')).toBeInTheDocument()
    act(() => vi.advanceTimersByTime(1_000))
    expect(screen.getByText('★ trialDaysLeft:1')).toBeInTheDocument()
    act(() => vi.advanceTimersByTime(DAY_MS))
    expect(screen.queryByText('trialUnlimited')).not.toBeInTheDocument()
    expect(screen.getByRole('link', { name: 'freeLimit' })).toBeInTheDocument()
  })

  it('reacts immediately to the trial runtime toggle', () => {
    useAuthStore.getState().setUser({
      ...user,
      freemium_trial_ends_at: new Date(Date.now() + DAY_MS).toISOString(),
    })
    const { result } = renderHook(() => useTrialStatus())
    expect(result.current).toMatchObject({
      freemiumTrialActive: true,
      trialDaysLeft: 1,
    })
    act(() => useConfigStore.setState({ freemiumTrialEnabled: false }))
    expect(result.current).toMatchObject({
      freemiumTrialActive: false,
      trialDaysLeft: 0,
    })
    act(() => useConfigStore.setState({ freemiumTrialEnabled: true }))
    expect(result.current.freemiumTrialActive).toBe(true)
  })

  it('ends the Stripe countdown without revoking persisted subscription access', () => {
    useAuthStore.getState().setUser({
      ...user,
      subscription_status: 'trialing',
      subscription_ends_at: new Date(Date.now() + 1_000).toISOString(),
    })
    const { result } = renderHook(() => useTrialStatus())
    expect(result.current.trialDaysLeft).toBe(1)
    act(() => vi.advanceTimersByTime(1_000))
    expect(result.current.trialDaysLeft).toBe(0)
    expect(isSubscribed(useAuthStore.getState().user, true)).toBe(true)
  })

  it.each(['invalid', '2026-11-14T00:00:00Z'])(
    'hides an invalid or expired countdown (%s)',
    (end) => {
      useAuthStore.getState().setUser({
        ...user,
        freemium_trial_ends_at: end,
        subscription_status: 'trialing',
        subscription_ends_at: end,
      })
      const { result } = renderHook(() => useTrialStatus())
      expect(result.current).toMatchObject({
        freemiumTrialActive: false,
        trialDaysLeft: 0,
      })
    }
  )

  it.each(['2026-11-15T23:59:59.500Z', '2026-11-17T23:59:59.500Z'])(
    'refreshes at UTC replenishment without minute polling (%s)',
    async (time) => {
      vi.setSystemTime(time)
      useFreemiumStore.setState({ lastFetch: Date.now() })
      renderHook(() => useFreemiumStatusRefresh(true))
      expect(mockApiFetch).not.toHaveBeenCalled()
      await act(() => vi.advanceTimersByTimeAsync(500))
      expect(mockApiFetch).toHaveBeenCalledTimes(1)
      await act(() => vi.advanceTimersByTimeAsync(60_000))
      expect(mockApiFetch).toHaveBeenCalledTimes(1)
    }
  )

  it('refreshes the expired trial snapshot inside the cache window', async () => {
    const end = new Date(Date.now() + 1_000).toISOString()
    useAuthStore.getState().setUser({ ...user, freemium_trial_ends_at: end })
    useFreemiumStore.setState({
      status: { ...status, trial_active: true, trial_ends_at: end },
    })
    renderHook(() => useFreemiumStatusRefresh(true))
    expect(mockApiFetch).not.toHaveBeenCalled()
    await act(() => vi.advanceTimersByTimeAsync(1_000))
    expect(mockApiFetch).toHaveBeenCalledTimes(1)
    expect(useFreemiumStore.getState().status?.trial_active).toBe(false)
  })

  it('refreshes on a runtime toggle and only stale focus events', async () => {
    renderHook(() => useFreemiumStatusRefresh(true))
    await act(async () => {
      window.dispatchEvent(new Event('focus'))
    })
    expect(mockApiFetch).not.toHaveBeenCalled()
    await act(async () => {
      useConfigStore.setState({ freemiumTrialEnabled: false })
    })
    expect(mockApiFetch).toHaveBeenCalledTimes(1)
    await act(() => vi.advanceTimersByTimeAsync(60_001))
    await act(async () => {
      window.dispatchEvent(new Event('focus'))
      document.dispatchEvent(new Event('visibilitychange'))
    })
    expect(mockApiFetch).toHaveBeenCalledTimes(2)
  })

  it('defers a hidden-tab boundary request until the tab is visible', async () => {
    const visibility = vi.spyOn(document, 'visibilityState', 'get')
    const end = new Date(Date.now() + 1_000).toISOString()
    useAuthStore.getState().setUser({ ...user, freemium_trial_ends_at: end })
    renderHook(() => useFreemiumStatusRefresh(true))
    visibility.mockReturnValue('hidden')
    await act(() => vi.advanceTimersByTimeAsync(1_000))
    expect(mockApiFetch).not.toHaveBeenCalled()
    visibility.mockReturnValue('visible')
    await act(async () => {
      document.dispatchEvent(new Event('visibilitychange'))
    })
    expect(mockApiFetch).toHaveBeenCalledTimes(1)
  })

  it('removes scheduled refreshes on logout and does not fetch for subscribers', async () => {
    const { unmount } = renderHook(() => useFreemiumStatusRefresh(true))
    act(() => useAuthStore.getState().logout())
    await act(() => vi.advanceTimersByTimeAsync(DAY_MS))
    window.dispatchEvent(new Event('focus'))
    expect(mockApiFetch).not.toHaveBeenCalled()
    unmount()
    useAuthStore.getState().startSession('other')
    useAuthStore.getState().setUser({ ...user, subscription_status: 'active' })
    renderHook(() => useFreemiumStatusRefresh(true))
    await act(() => vi.advanceTimersByTimeAsync(DAY_MS))
    expect(mockApiFetch).not.toHaveBeenCalled()
  })
})
