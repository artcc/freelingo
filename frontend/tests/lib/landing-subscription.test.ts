import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import { getLandingSubscriptionState } from '@/lib/landing-subscription'
import { restoreAccessToken } from '@/lib/api'
import { useAuthStore, type User } from '@/store/auth'

const json = (data: unknown, status = 200) =>
  new Response(JSON.stringify(data), { status })

const knownUser: User = {
  id: 1,
  username: 'subscriber',
  displayName: 'Subscriber',
  role: 'user',
  conversation_max_duration: 300,
  conversation_inactivity_timeout: 30,
  trial_used: true,
}

beforeEach(() => {
  vi.stubGlobal('fetch', vi.fn())
  useAuthStore.getState().startSession('expired-token')
})
afterEach(() => vi.unstubAllGlobals())

describe('landing subscription authentication', () => {
  it.each([
    { context: 'an expired token', accessToken: 'expired-token' },
    { context: 'only a cookie', accessToken: null },
  ])(
    'binds the next restoration to the subscriber recognized from $context',
    async ({ accessToken }) => {
      useAuthStore.setState({ accessToken })
      vi.mocked(fetch).mockImplementation(async (url, options) => {
        if (url === '/api/auth/refresh')
          return json({ access_token: 'fresh-token' })
        if (url === '/api/auth/me') {
          return new Headers(options?.headers).get('Authorization') ===
            'Bearer fresh-token'
            ? json({ subscription_status: 'active', trial_used: true })
            : json({}, 401)
        }
        return json({}, 404)
      })
      const state = getLandingSubscriptionState()
      const navigation = getLandingSubscriptionState()
      expect(await state).toEqual({
        subscribed: true,
        paymentRecovery: false,
        trialUsed: true,
      })
      expect(await navigation).toEqual(await state)
      expect(useAuthStore.getState().user).toBeNull()
      expect(await restoreAccessToken()).toBe('fresh-token')
      expect(fetch).toHaveBeenCalledTimes(2)
      expect(fetch).toHaveBeenNthCalledWith(1, '/api/auth/refresh', {
        method: 'POST',
        credentials: 'include',
        ...(accessToken
          ? { headers: { Authorization: `Bearer ${accessToken}` } }
          : {}),
      })
      expect(fetch).toHaveBeenNthCalledWith(2, '/api/auth/me', {
        headers: { Authorization: 'Bearer fresh-token' },
        credentials: 'include',
      })
    }
  )

  it('shares pending HTTP renewal with other authentication consumers', async () => {
    useAuthStore.setState({ accessToken: null })
    let finish!: (response: Response) => void
    vi.mocked(fetch)
      .mockReturnValueOnce(
        new Promise((resolve) => {
          finish = resolve
        })
      )
      .mockResolvedValueOnce(json({ subscription_status: 'trialing' }))
    const restoration = restoreAccessToken()
    const pricing = getLandingSubscriptionState()
    const navigation = getLandingSubscriptionState()
    expect(fetch).toHaveBeenCalledTimes(1)
    finish(json({ access_token: 'fresh-token' }))
    expect(await restoration).toBe('fresh-token')
    expect(await pricing).toMatchObject({ subscribed: true })
    expect(await navigation).toEqual(await pricing)
    expect(fetch).toHaveBeenCalledTimes(2)
  })

  it.each(['refresh', 'me-401', 'me-503', 'network'])(
    'does not cache %s failure or log out the public-page visitor',
    async (failure) => {
      const { sessionVersion } = useAuthStore.getState()
      if (failure === 'network')
        vi.mocked(fetch).mockRejectedValueOnce(new TypeError('Offline'))
      else if (failure === 'refresh')
        vi.mocked(fetch).mockResolvedValueOnce(json({}, 401))
      else
        vi.mocked(fetch)
          .mockResolvedValueOnce(json({ access_token: 'fresh-token' }))
          .mockResolvedValueOnce(json({}, failure === 'me-401' ? 401 : 503))
      expect(await getLandingSubscriptionState()).toEqual({
        subscribed: false,
        paymentRecovery: false,
        trialUsed: null,
      })
      expect(useAuthStore.getState()).toMatchObject({
        sessionVersion,
        accessToken: 'expired-token',
      })
      vi.mocked(fetch)
        .mockResolvedValueOnce(json({ access_token: 'fresh-token-2' }))
        .mockResolvedValueOnce(
          json({ subscription_status: 'active', trial_used: true })
        )
      expect(await getLandingSubscriptionState()).toEqual({
        subscribed: true,
        paymentRecovery: false,
        trialUsed: true,
      })
      expect(useAuthStore.getState()).toMatchObject({
        sessionVersion,
        accessToken: 'fresh-token-2',
      })
    }
  )

  it.each(['active', 'past_due'] as const)(
    'retains known %s status but not trial eligibility when /me fails',
    async (subscription_status) => {
      const user = { ...knownUser, subscription_status }
      useAuthStore.getState().setUser(user)
      vi.mocked(fetch)
        .mockResolvedValueOnce(json({ access_token: 'fresh-token' }))
        .mockResolvedValueOnce(json({}, 503))

      expect(await getLandingSubscriptionState()).toEqual({
        subscribed: subscription_status === 'active',
        paymentRecovery: subscription_status === 'past_due',
        trialUsed: null,
      })
      expect(useAuthStore.getState().user).toBe(user)
      expect(useAuthStore.getState().accessToken).toBe('expired-token')
    }
  )

  it('retains a landing-confirmed recovery state on failure until a newer profile supersedes it', async () => {
    vi.mocked(fetch)
      .mockResolvedValueOnce(json({ access_token: 'first-token' }))
      .mockResolvedValueOnce(json({ subscription_status: 'past_due', trial_used: false }))
      .mockResolvedValueOnce(json({ access_token: 'next-token' }))
      .mockResolvedValueOnce(json({}, 503))
    await getLandingSubscriptionState()
    expect(useAuthStore.getState().user).toBeNull()
    expect(await getLandingSubscriptionState()).toEqual({
      subscribed: false,
      paymentRecovery: true,
      trialUsed: null,
    })
    useAuthStore.getState().setUser({ ...knownUser, subscription_status: 'active' })
    vi.mocked(fetch).mockResolvedValueOnce(json({}, 503))
    expect(await getLandingSubscriptionState()).toEqual({
      subscribed: true,
      paymentRecovery: false,
      trialUsed: null,
    })
  })

  it('does not replace a newer token published while /me was pending', async () => {
    useAuthStore.setState({ accessToken: null })
    let finish!: (response: Response) => void
    vi.mocked(fetch)
      .mockResolvedValueOnce(json({ access_token: 'fresh-token' }))
      .mockReturnValueOnce(
        new Promise((resolve) => {
          finish = resolve
        })
      )
    const lookup = getLandingSubscriptionState()
    await vi.waitFor(() => expect(fetch).toHaveBeenCalledTimes(2))
    useAuthStore.getState().setTokens('newer-token')
    finish(json({ subscription_status: 'active', trial_used: true }))
    expect(await lookup).toEqual({
      subscribed: false,
      paymentRecovery: false,
      trialUsed: null,
    })
    expect(useAuthStore.getState().accessToken).toBe('newer-token')
  })

  it('does not clear a newer pending read when an old body completes', async () => {
    let finish!: (data: unknown) => void
    const response = json({})
    const readBody = vi.spyOn(response, 'json').mockReturnValue(
      new Promise((resolve) => {
        finish = resolve
      })
    )
    vi.mocked(fetch)
      .mockResolvedValueOnce(json({ access_token: 'first-token' }))
      .mockResolvedValueOnce(response)
    const old = getLandingSubscriptionState()
    await vi.waitFor(() => expect(readBody).toHaveBeenCalled())
    useAuthStore.getState().startSession('second-token')
    const secondUser: User = {
      ...knownUser,
      id: 2,
      subscription_status: 'active',
    }
    useAuthStore.getState().setUser(secondUser)
    let finishCurrent!: (response: Response) => void
    vi.mocked(fetch)
      .mockResolvedValueOnce(json({ access_token: 'second-fresh-token' }))
      .mockReturnValueOnce(
        new Promise((resolve) => {
          finishCurrent = resolve
        })
      )
    const current = getLandingSubscriptionState()
    await vi.waitFor(() => expect(fetch).toHaveBeenCalledTimes(4))
    finish({ subscription_status: 'paused' })
    expect(await old).toEqual({
      subscribed: false,
      paymentRecovery: false,
      trialUsed: null,
    })
    expect(useAuthStore.getState().accessToken).toBe('second-token')
    expect(useAuthStore.getState().user).toBe(secondUser)
    const navigation = getLandingSubscriptionState()
    finishCurrent(json({ subscription_status: 'active' }))
    expect(await navigation).toEqual(await current)
    expect(await current).toMatchObject({ subscribed: true })
    expect(fetch).toHaveBeenCalledTimes(4)
    expect(useAuthStore.getState().accessToken).toBe('second-fresh-token')
  })

  it('rechecks payment recovery when the same session returns after cancellation', async () => {
    vi.mocked(fetch)
      .mockResolvedValueOnce(json({ access_token: 'fresh-token' }))
      .mockResolvedValueOnce(
        json({ subscription_status: 'past_due', trial_used: true })
      )
      .mockResolvedValueOnce(json({ access_token: 'next-token' }))
      .mockResolvedValueOnce(
        json({ subscription_status: 'canceled', trial_used: true })
      )
    expect(await getLandingSubscriptionState()).toEqual({
      subscribed: false,
      paymentRecovery: true,
      trialUsed: true,
    })
    expect(await getLandingSubscriptionState()).toEqual({
      subscribed: false,
      paymentRecovery: false,
      trialUsed: true,
    })
    expect(fetch).toHaveBeenCalledTimes(4)
    expect(fetch).toHaveBeenNthCalledWith(3, '/api/auth/refresh', {
      method: 'POST',
      credentials: 'include',
      headers: { Authorization: 'Bearer fresh-token' },
    })
  })

  it.each(['past_due', 'unpaid', 'paused'])(
    'keeps the pricing link available for %s payment recovery',
    async (status) => {
      vi.mocked(fetch)
        .mockResolvedValueOnce(json({ access_token: 'fresh-token' }))
        .mockResolvedValueOnce(json({ subscription_status: status }))

      const navigation = getLandingSubscriptionState()
      const state = getLandingSubscriptionState()
      expect(await navigation).toEqual(await state)
      expect(await state).toEqual({
        subscribed: false,
        paymentRecovery: true,
        trialUsed: null,
      })
      expect(fetch).toHaveBeenCalledTimes(2)
    }
  )

  it('keeps missing trial eligibility unknown instead of promising a free trial', async () => {
    vi.mocked(fetch)
      .mockResolvedValueOnce(json({ access_token: 'fresh-token' }))
      .mockResolvedValueOnce(json({ subscription_status: 'none' }))

    expect(await getLandingSubscriptionState()).toEqual({
      subscribed: false,
      paymentRecovery: false,
      trialUsed: null,
    })
  })
})
