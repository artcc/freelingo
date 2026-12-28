import React from 'react'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import {
  act,
  cleanup,
  fireEvent,
  render,
  screen,
  waitFor,
} from '@testing-library/react'
import { PaywallBanner } from '@/components/billing/PaywallBanner'
import { BillingSection } from '@/components/settings/BillingSection'
import PricingSection from '@/components/billing/PricingSection'
import { LandingNav } from '@/components/ui/landing-nav'
import OnboardingPage from '@/app/(auth)/onboarding/page'
import DashboardPage from '@/app/(app)/dashboard/page'
import { restoreAccessToken } from '@/lib/api'
import { useBillingPortal } from '@/hooks/useBillingPortal'
import { useAuthStore, type User } from '@/store/auth'
import { useConfigStore } from '@/store/config'
import { useLanguageStore } from '@/store/language'

const { apiFetch, landingState, push } = vi.hoisted(() => ({
  apiFetch: vi.fn(),
  landingState: vi.fn(),
  push: vi.fn(),
}))
vi.mock('@/lib/api', () => ({ apiFetch, restoreAccessToken: vi.fn() }))
vi.mock('@/lib/landing-subscription', () => ({
  getLandingSubscriptionState: landingState,
}))
vi.mock('next-intl', () => ({
  useLocale: () => 'es',
  useTranslations: () => (key: string, values?: { provider?: string }) =>
    key === 'managedBy' ? `${key}:${values?.provider}` : key,
}))
vi.mock('next/navigation', () => ({
  useRouter: () => ({ push }),
  useSearchParams: () => new URLSearchParams(),
}))
vi.mock('@/components/tour/OnboardingTour', () => ({ default: () => null }))
vi.mock('@/components/whats-new/WhatsNew', () => ({ default: () => null }))

const profile: User = {
  id: 1,
  username: 'learner',
  displayName: 'Learner',
  role: 'user',
  subscription_status: 'none',
  trial_used: false,
  conversation_max_duration: 1800,
  conversation_inactivity_timeout: 180,
}
const json = (data: unknown, status = 200) =>
  new Response(JSON.stringify(data), { status })
const savedProfile = (status = 'none') => ({
  ...profile,
  display_name: profile.displayName,
  target_language: 'en-GB',
  freemium_trial_used: true,
  subscription_status: status,
})

beforeEach(() => {
  apiFetch.mockReset()
  landingState.mockReset()
  push.mockReset()
  useAuthStore.getState().startSession('token')
  useAuthStore.getState().setUser(profile)
  useConfigStore.setState({
    loaded: true,
    stripeEnabled: true,
    stripeTrialDays: 0,
    freemiumTrialEnabled: false,
    load: vi.fn().mockResolvedValue(undefined),
  })
  useLanguageStore.setState({
    activeLanguage: null,
    availableLanguageCodes: ['en-GB'],
    fetchLanguages: vi.fn().mockResolvedValue(true),
  })
  Object.defineProperty(window, 'location', {
    configurable: true,
    value: { assign: vi.fn() },
  })
})
afterEach(cleanup)

async function renderPortal(component: string) {
  useAuthStore
    .getState()
    .setUser({ ...profile, subscription_status: 'past_due' })
  if (component === 'dashboard') {
    apiFetch
      .mockResolvedValueOnce(json({}))
      .mockResolvedValueOnce(json({ lessons: [] }))
  }
  if (component === 'landing') {
    landingState.mockResolvedValue({
      subscribed: false,
      paymentRecovery: true,
      trialUsed: false,
    })
  }
  const view = render(
    component === 'paywall' ? (
      <PaywallBanner />
    ) : component === 'settings' ? (
      <BillingSection />
    ) : component === 'landing' ? (
      <PricingSection
        allowRegistration
        stripeEnabled
        hasSession
        trialDays={0}
        priceMonthly={10}
        priceYearly={100}
        totalPriceMonthly={0}
        totalPriceYearly={0}
      />
    ) : (
      <DashboardPage />
    )
  )
  await screen.findByText('updatePayment')
  return view
}

describe.each(['paywall', 'settings', 'dashboard', 'landing'])(
  'billing portal in %s',
  (component) => {
    it.each(['session', 'unmount', 'body', 'error'])(
      'ignores a response after %s invalidation',
      async (invalidation) => {
        const view = await renderPortal(component)
        let resolveResponse!: (response: Response) => void
        let resolveBody!: (body: unknown) => void
        const body = new Promise((resolve) => {
          resolveBody = resolve
        })
        const decode = vi.fn(() => body)
        if (invalidation === 'body') {
          apiFetch.mockResolvedValueOnce({ ok: true, json: decode })
        } else {
          apiFetch.mockReturnValueOnce(
            new Promise<Response>((resolve) => {
              resolveResponse = resolve
            })
          )
        }
        fireEvent.click(screen.getByText('updatePayment'))
        const options = apiFetch.mock.lastCall![1]
        expect(options.signal.aborted).toBe(false)
        if (invalidation === 'body')
          await waitFor(() => expect(decode).toHaveBeenCalledOnce())
        if (invalidation === 'unmount') view.unmount()
        else
          act(() => {
            useAuthStore.getState().startSession('different-account')
            useAuthStore
              .getState()
              .setUser({ ...profile, id: 2, subscription_status: 'past_due' })
          })
        expect(options.signal.aborted).toBe(true)
        await act(async () => {
          const url = 'https://billing.stripe.com/session/previous-account'
          if (invalidation === 'body') resolveBody({ url })
          else
            resolveResponse(json({ url }, invalidation === 'error' ? 503 : 200))
        })
        expect(window.location.assign).not.toHaveBeenCalled()
        expect(screen.queryByText('portalError')).toBeNull()
        if (invalidation !== 'unmount') {
          expect(await screen.findByText('updatePayment')).not.toBeDisabled()
          apiFetch.mockResolvedValueOnce(
            json({ url: 'https://billing.stripe.com/session/current-account' })
          )
          fireEvent.click(screen.getByText('updatePayment'))
          await waitFor(() =>
            expect(window.location.assign).toHaveBeenCalledWith(
              'https://billing.stripe.com/session/current-account'
            )
          )
        }
      }
    )

    it('allows retry after a provider failure', async () => {
      await renderPortal(component)
      apiFetch.mockResolvedValueOnce(json({}, 503))
      fireEvent.click(screen.getByText('updatePayment'))
      await screen.findByText('portalError')
      expect(screen.getByText('updatePayment')).not.toBeDisabled()
      apiFetch.mockResolvedValueOnce(
        json({ url: 'https://billing.stripe.com/session/retry' })
      )
      fireEvent.click(screen.getByText('updatePayment'))
      await waitFor(() =>
        expect(window.location.assign).toHaveBeenCalledWith(
          'https://billing.stripe.com/session/retry'
        )
      )
      expect(screen.queryByText('portalError')).toBeNull()
    })
  }
)

const missingSubscription = { detail: 'No active subscription found' }

it('keeps the first portal request alive when recovery becomes available', async () => {
  function PortalAction({ recovery }: { recovery: boolean }) {
    const { openPortal } = useBillingPortal({ paymentRecovery: recovery })
    const button = React.useRef<HTMLButtonElement>(null)
    // Click as soon as the landing's profile lookup makes recovery available.
    React.useLayoutEffect(() => {
      if (recovery) button.current?.click()
    }, [recovery])
    return recovery ? <button ref={button} onClick={openPortal} /> : null
  }

  useAuthStore
    .getState()
    .setUser({ ...profile, subscription_status: 'past_due' })
  apiFetch.mockResolvedValueOnce(
    json({ url: 'https://billing.stripe.com/session/current' })
  )
  const view = render(<PortalAction recovery={false} />)
  view.rerender(<PortalAction recovery />)
  expect(apiFetch.mock.lastCall?.[1].signal.aborted).toBe(false)
  await waitFor(() =>
    expect(window.location.assign).toHaveBeenCalledWith(
      'https://billing.stripe.com/session/current'
    )
  )
})

describe.each(['landing', 'settings'])('plan fallback in %s', (component) => {
  const monthlyLabel =
    component === 'landing' ? /^ctaRegisterTrialUsed\b/ : 'planMonthly'

  it('requires a separate plan choice after the portal confirms no subscription', async () => {
    await renderPortal(component)
    expect(screen.queryAllByText(monthlyLabel)).toHaveLength(0)
    apiFetch.mockResolvedValueOnce(json(missingSubscription, 400))
    fireEvent.click(screen.getByRole('button', { name: 'updatePayment' }))
    const buttons = await screen.findAllByRole('button', { name: monthlyLabel })
    if (component === 'landing') {
      expect(buttons).toHaveLength(3)
      buttons.forEach((button) => expect(button).toBeEnabled())
    } else {
      expect(screen.getByRole('button', { name: /planYearly/ })).toBeEnabled()
    }
    expect(apiFetch.mock.calls.map(([path]) => path)).toEqual([
      '/api/billing/portal',
    ])
    expect(window.location.assign).not.toHaveBeenCalled()
    const url = 'https://checkout.stripe.com/pay/monthly'
    apiFetch.mockResolvedValueOnce(json({ url }))
    fireEvent.click(buttons[0])
    await waitFor(() => expect(window.location.assign).toHaveBeenCalledWith(url))
    expect(apiFetch).toHaveBeenLastCalledWith('/api/billing/checkout', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ plan: 'monthly' }),
      signal: expect.any(AbortSignal),
    })
  })

  it.each([
    [503, missingSubscription],
    [400, { detail: 'No active subscription found.' }],
  ] as const)('keeps recovery retryable for %i %j', async (status, body) => {
    await renderPortal(component)
    apiFetch.mockResolvedValueOnce(json(body, status))
    fireEvent.click(screen.getByRole('button', { name: 'updatePayment' }))
    expect(await screen.findByRole('alert')).toHaveTextContent('portalError')
    expect(screen.getByRole('button', { name: 'updatePayment' })).toBeEnabled()
    expect(screen.queryAllByText(monthlyLabel)).toHaveLength(0)
  })

  it.each(['session', 'status'])(
    'discards the plan choice after a %s change',
    async (change) => {
      await renderPortal(component)
      apiFetch.mockResolvedValueOnce(json(missingSubscription, 400))
      fireEvent.click(screen.getByRole('button', { name: 'updatePayment' }))
      await screen.findAllByRole('button', { name: monthlyLabel })
      act(() => {
        if (change === 'session') {
          useAuthStore.getState().startSession('other-session')
          useAuthStore.getState().setUser({
            ...profile,
            id: 2,
            subscription_status: 'past_due',
          })
        } else {
          useAuthStore.getState().setUser({
            ...profile,
            subscription_status: 'paused',
          })
        }
      })
      expect(
        await screen.findByRole('button', { name: 'updatePayment' })
      ).toBeEnabled()
      expect(screen.queryAllByText(monthlyLabel)).toHaveLength(0)
    }
  )

  it('ignores missing subscription decoded after a session change', async () => {
    await renderPortal(component)
    const body = Promise.withResolvers<unknown>()
    const decode = vi.fn(() => body.promise)
    apiFetch.mockResolvedValueOnce({ ok: false, status: 400, json: decode })
    fireEvent.click(screen.getByRole('button', { name: 'updatePayment' }))
    await waitFor(() => expect(decode).toHaveBeenCalledOnce())
    act(() => {
      useAuthStore.getState().startSession('other-session')
      useAuthStore
        .getState()
        .setUser({ ...profile, id: 2, subscription_status: 'past_due' })
    })
    expect(apiFetch.mock.lastCall![1].signal.aborted).toBe(true)
    await act(async () => body.resolve(missingSubscription))
    expect(
      await screen.findByRole('button', { name: 'updatePayment' })
    ).toBeEnabled()
    expect(screen.queryAllByText(monthlyLabel)).toHaveLength(0)
    expect(window.location.assign).not.toHaveBeenCalled()
  })
})

it('keeps an immediate checkout alive when the landing first offers plan selection', async () => {
  landingState.mockResolvedValue({
    subscribed: false,
    paymentRecovery: true,
    trialUsed: false,
  })
  const url = 'https://checkout.stripe.com/pay/monthly'
  apiFetch
    .mockResolvedValueOnce(json(missingSubscription, 400))
    .mockResolvedValueOnce(json({ url }))
  let clicked = false
  render(
    <React.Profiler
      id="landing"
      onRender={() => {
        const monthly = document.querySelector<HTMLButtonElement>(
          'button[aria-label="ctaRegisterTrialUsed planMonthlyName"]'
        )
        if (!monthly || clicked) return
        clicked = true
        monthly.click()
      }}
    >
      <PricingSection
        hasSession
        allowRegistration
        stripeEnabled
        trialDays={0}
        priceMonthly={10}
        priceYearly={100}
        totalPriceMonthly={0}
        totalPriceYearly={0}
      />
    </React.Profiler>
  )
  fireEvent.click(await screen.findByRole('button', { name: 'updatePayment' }))
  await waitFor(() => expect(window.location.assign).toHaveBeenCalledWith(url))
})

it('restores the landing access token before requesting the portal', async () => {
  useAuthStore.setState({ accessToken: null })
  await renderPortal('landing')
  const token = Promise.withResolvers<string>()
  vi.mocked(restoreAccessToken).mockReturnValueOnce(token.promise)
  const url = 'https://billing.stripe.com/session/restored'
  apiFetch.mockResolvedValueOnce(json({ url }))
  fireEvent.click(screen.getByRole('button', { name: 'updatePayment' }))
  expect(restoreAccessToken).toHaveBeenCalledWith(expect.any(AbortSignal))
  expect(apiFetch).not.toHaveBeenCalled()
  await act(async () => token.resolve('restored-token'))
  expect(window.location.assign).toHaveBeenCalledWith(url)
})

it('updates the provider alongside Premium status without changing portal navigation', async () => {
  const { setUser } = useAuthStore.getState()
  const active = { ...profile, subscription_status: 'active' as const }
  setUser({
    ...active,
    subscription_provider: 'apple',
    cancel_at_period_end: true,
  })
  render(<BillingSection />)
  expect(screen.getByText('managedBy:Apple')).toBeInTheDocument()
  expect(screen.getByText('statusCanceling')).toBeInTheDocument()
  act(() => setUser({ ...active, subscription_provider: 'stripe' }))
  expect(screen.queryByText('managedBy:Apple')).toBeNull()
  expect(screen.getByText('managedBy:Stripe')).toBeInTheDocument()
  act(() => setUser({ ...active, subscription_provider: 'android' }))
  expect(screen.getByText('managedBy:Google Play')).toBeInTheDocument()
  act(() => setUser({ ...active, subscription_provider: null }))
  expect(screen.queryByText(/managedBy/)).toBeNull()
  act(() =>
    setUser({
      ...profile,
      subscription_status: 'trialing',
      subscription_provider: 'apple',
    })
  )
  expect(screen.getByText('managedBy:Apple')).toBeInTheDocument()
  expect(apiFetch).not.toHaveBeenCalled()
  const url = 'https://billing.stripe.com/session/test'
  apiFetch.mockResolvedValueOnce(json({ url }))
  fireEvent.click(screen.getByRole('button', { name: 'manage' }))
  await waitFor(() => expect(window.location.assign).toHaveBeenCalledWith(url))
  expect(apiFetch).toHaveBeenCalledTimes(1)
  expect(apiFetch).toHaveBeenCalledWith(
    '/api/billing/portal',
    expect.objectContaining({ method: 'POST' })
  )
})

it('hides the provider for a no-card trial and after expiration', () => {
  useConfigStore.setState({ freemiumTrialEnabled: true })
  const { setUser } = useAuthStore.getState()
  const user = { ...profile, subscription_provider: 'stripe' as const }
  setUser({
    ...user,
    freemium_trial_ends_at: new Date(Date.now() + 86400000).toISOString(),
  })
  render(<BillingSection />)
  expect(screen.getByText('noCardTrialStatus')).toBeInTheDocument()
  expect(screen.queryByText(/managedBy/)).toBeNull()
  act(() => setUser({ ...user, subscription_status: 'canceled' }))
  expect(screen.getByText('statusCanceled')).toBeInTheDocument()
  expect(screen.queryByText(/managedBy/)).toBeNull()
})

it('keeps management for active accounts without a portal in Settings', async () => {
  useAuthStore.getState().setUser({ ...profile, subscription_status: 'active' })
  apiFetch.mockResolvedValueOnce(json(missingSubscription, 400))
  render(<BillingSection />)
  expect(screen.queryByText(/managedBy/)).toBeNull()
  fireEvent.click(screen.getByRole('button', { name: 'manage' }))
  expect(await screen.findByRole('alert')).toHaveTextContent('portalError')
  expect(screen.getByRole('button', { name: 'manage' })).toBeEnabled()
  expect(screen.queryByText('planMonthly')).toBeNull()
})

async function showCheckout(component: string) {
  if (component === 'onboarding') {
    apiFetch.mockResolvedValueOnce(json(savedProfile()))
    const view = render(<OnboardingPage />)
    await waitFor(() =>
      expect(screen.getByRole('button', { name: 'next' })).toBeEnabled()
    )
    fireEvent.click(screen.getByText('next'))
    fireEvent.click(screen.getByText('continue'))
    await screen.findByText('trialNoChargeTrialUsed')
    return { ...view, button: 'trialCtaMonthlyTrialUsed', error: 'trialError' }
  }
  landingState.mockResolvedValue({ subscribed: false, trialUsed: false })
  const view = render(
    <PricingSection
      allowRegistration
      stripeEnabled
      hasSession
      trialDays={0}
      priceMonthly={10}
      priceYearly={100}
      totalPriceMonthly={0}
      totalPriceYearly={0}
    />
  )
  await screen.findByRole('button', {
    name: 'ctaRegisterTrialUsed planMonthlyName',
  })
  return { ...view, button: 'ctaRegisterTrialUsed', error: 'checkoutError' }
}

it('removes both the landing offer and its navigation link when Checkout confirms Premium', async () => {
  landingState.mockResolvedValue({
    subscribed: false,
    paymentRecovery: false,
    trialUsed: false,
  })
  render(
    <>
      <LandingNav
        hasSession
        stripeEnabled
        navFeatures="Features"
        navApps="Apps"
        navReviews="Reviews"
        navPricing="Prices"
        navFAQ="FAQ"
        signIn="Sign in"
        dashboard="Dashboard"
        showReviews={false}
      />
      <PricingSection
        hasSession
        allowRegistration
        stripeEnabled
        trialDays={0}
        priceMonthly={10}
        priceYearly={100}
        totalPriceMonthly={0}
        totalPriceYearly={0}
      />
    </>
  )
  expect(await screen.findByRole('link', { name: 'Prices' })).toHaveAttribute(
    'href',
    '#pricing'
  )
  const menu = screen.getByRole('button', { name: 'openMenu', expanded: false })
  fireEvent.click(menu)
  expect(menu).toHaveAttribute('aria-expanded', 'true')
  const navigation = document.getElementById(menu.getAttribute('aria-controls')!)
  expect(navigation?.querySelector('a[href="#apps"]')).toHaveTextContent('Apps')
  const prices = navigation?.querySelector<HTMLAnchorElement>('a[href="#pricing"]')
  expect(prices).toBeTruthy()
  fireEvent.click(prices!)
  expect(menu).toHaveAttribute('aria-expanded', 'false')
  apiFetch
    .mockResolvedValueOnce(json({ detail: 'subscription_already_active' }, 409))
    .mockResolvedValueOnce(json(savedProfile('active')))
  fireEvent.click(
    screen.getByRole('button', { name: 'ctaRegisterTrialUsed planMonthlyName' })
  )
  await waitFor(() => expect(screen.queryByText('pricingTitle')).toBeNull())
  expect(screen.queryByRole('link', { name: 'Prices' })).toBeNull()
  expect(screen.getByRole('link', { name: 'Apps' })).toHaveAttribute('href', '#apps')
  expect(window.location.assign).not.toHaveBeenCalled()
})

describe.each(['onboarding', 'landing'])(
  'Checkout recovery in %s',
  (component) => {
    it.each(['active', 'trialing'])(
      'recovers a confirmed %s subscription',
      async (status) => {
        const view = await showCheckout(component)
        apiFetch
          .mockResolvedValueOnce(
            json({ detail: 'subscription_already_active' }, 409)
          )
          .mockResolvedValueOnce(json(savedProfile(status)))
        fireEvent.click(screen.getAllByText(view.button)[0])
        await waitFor(() =>
          expect(useAuthStore.getState().user?.subscription_status).toBe(status)
        )
        expect(screen.queryByText(view.error)).toBeNull()
        expect(window.location.assign).not.toHaveBeenCalled()
        if (component === 'onboarding')
          expect(push).toHaveBeenCalledWith('/dashboard')
        else expect(screen.queryByText('pricingTitle')).toBeNull()
      }
    )

    it.each(['provider', 'profile', 'unsubscribed', 'pending'])(
      'allows retry after %s failure without claiming Premium',
      async (failure) => {
        const view = await showCheckout(component)
        const before = apiFetch.mock.calls.length
        apiFetch.mockResolvedValueOnce(
          json(
            {
              detail:
                failure === 'pending'
                  ? 'subscription_payment_pending'
                  : 'subscription_already_active',
            },
            failure === 'provider' ? 503 : 409
          )
        )
        if (failure === 'profile') apiFetch.mockResolvedValueOnce(json({}, 503))
        if (failure === 'unsubscribed')
          apiFetch.mockResolvedValueOnce(json(savedProfile()))
        fireEvent.click(screen.getAllByText(view.button)[0])
        await screen.findByText(view.error)
        expect(useAuthStore.getState().user?.subscription_status).toBe('none')
        expect(window.location.assign).not.toHaveBeenCalled()
        expect(push).not.toHaveBeenCalled()
        expect(apiFetch.mock.calls.length - before).toBe(
          ['profile', 'unsubscribed'].includes(failure) ? 2 : 1
        )
        expect(
          screen.getAllByText(view.button)[0].closest('button')
        ).not.toBeDisabled()
        apiFetch.mockResolvedValueOnce(
          json({ url: 'https://checkout.stripe.com/retry' })
        )
        fireEvent.click(screen.getAllByText(view.button)[0])
        await waitFor(() =>
          expect(window.location.assign).toHaveBeenCalledWith(
            'https://checkout.stripe.com/retry'
          )
        )
      }
    )

    it.each(['session', 'unmount'])(
      'ignores a recovered profile decoded after %s invalidation',
      async (invalidation) => {
        const view = await showCheckout(component)
        let finish!: (body: unknown) => void
        const body = new Promise((resolve) => {
          finish = resolve
        })
        const decode = vi.fn(() => body)
        apiFetch
          .mockResolvedValueOnce(
            json({ detail: 'subscription_already_active' }, 409)
          )
          .mockResolvedValueOnce({ ok: true, json: decode })
        fireEvent.click(screen.getAllByText(view.button)[0])
        await waitFor(() => expect(decode).toHaveBeenCalledOnce())
        if (invalidation === 'unmount') view.unmount()
        else
          act(() => {
            useAuthStore.getState().startSession('different-account')
            useAuthStore.getState().setUser({ ...profile, id: 2 })
          })
        await act(async () => finish(savedProfile('active')))
        expect(useAuthStore.getState().user?.subscription_status).toBe('none')
        if (invalidation === 'session')
          expect(useAuthStore.getState().user?.id).toBe(2)
        if (invalidation === 'session' && component === 'landing') {
          const buttons = await screen.findAllByText(view.button)
          expect(buttons[0].closest('button')).not.toBeDisabled()
        }
        expect(push).not.toHaveBeenCalled()
        expect(window.location.assign).not.toHaveBeenCalled()
        expect(screen.queryByText(view.error)).toBeNull()
      }
    )
  }
)

describe.each(['onboarding', 'paywall', 'dashboard'])(
  'trial eligibility in %s',
  (component) => {
    it.each([
      [0, false],
      [7, false],
      [7, true],
      [0, true],
    ] as const)(
      'uses configured days=%s and previous use=%s',
      async (days, used) => {
        useConfigStore.setState({ stripeTrialDays: days })
        useAuthStore.getState().setUser({ ...profile, trial_used: used })
        const eligible = days > 0 && !used
        if (component === 'onboarding') {
          apiFetch.mockResolvedValueOnce(
            json({ ...savedProfile(), trial_used: used })
          )
          render(<OnboardingPage />)
          await waitFor(() =>
            expect(screen.getByRole('button', { name: 'next' })).toBeEnabled()
          )
          fireEvent.click(screen.getByText('next'))
          fireEvent.click(screen.getByText('continue'))
          await screen.findByText(
            eligible ? 'trialNoCharge' : 'trialNoChargeTrialUsed'
          )
          expect(
            screen.getByText(eligible ? 'trialTitle' : 'trialTitleTrialUsed')
          ).toBeInTheDocument()
        } else if (component === 'paywall') {
          render(<PaywallBanner />)
          expect(
            screen.getByText(
              eligible ? 'paywallNoCharge' : 'paywallNoChargeTrialUsed'
            )
          ).toBeInTheDocument()
        } else {
          apiFetch
            .mockResolvedValueOnce(json({}))
            .mockResolvedValueOnce(json({ lessons: [] }))
          render(<DashboardPage />)
          const terms = eligible ? 'cardTrialTerms' : 'paidTerms'
          expect(await screen.findByText(terms)).toBeVisible()
          expect(
            screen.getByRole('button', { name: 'planMonthly' })
          ).toHaveAccessibleDescription(`monthlyCommitment ${terms}`)
        }
      }
    )
  }
)
