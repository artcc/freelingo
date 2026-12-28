import { act, cleanup, fireEvent, render, screen } from '@testing-library/react'
import { NextIntlClientProvider } from 'next-intl'
import { afterEach, expect, it, vi } from 'vitest'
import SettingsLayout from '@/app/(app)/settings/layout'
import PreferencesPage from '@/app/(app)/settings/preferences/page'
import PlanSettingsPage from '@/app/(app)/settings/plan/page'
import { useAuthStore } from '@/store/auth'
import { useConfigStore } from '@/store/config'
import en from '../../../messages/en.json'

const router = vi.hoisted(() => ({ replace: vi.fn() }))
vi.mock('next/navigation', () => ({
  usePathname: () => window.location.pathname,
  useRouter: () => router,
  useSearchParams: () => new URLSearchParams(window.location.search),
}))

function openSettings(url: string) {
  window.history.replaceState(null, '', url)
  render(
    <NextIntlClientProvider locale="en" messages={en} timeZone="UTC">
      <SettingsLayout>
        {window.location.pathname === '/settings/preferences' ? (
          <PreferencesPage />
        ) : (
          <PlanSettingsPage />
        )}
      </SettingsLayout>
    </NextIntlClientProvider>
  )
}

afterEach(() => {
  cleanup()
  vi.unstubAllGlobals()
  router.replace.mockReset()
  window.history.replaceState(null, '', '/')
  useAuthStore.setState(useAuthStore.getInitialState(), true)
  useConfigStore.setState(useConfigStore.getInitialState(), true)
})

it.each([1, 2])(
  'checks the account restored in a new plan tab (account %i)',
  (id) => {
    useAuthStore.getState().setUser({
      id,
      username: 'learner',
      displayName: 'Learner',
      role: 'user',
      subscription_status: 'none',
      conversation_max_duration: 900,
      conversation_inactivity_timeout: 60,
    })
    useConfigStore.setState({ loaded: true, stripeEnabled: true })
    openSettings('/settings/plan#account=1')
    if (id === 1) {
      expect(
        screen.getByRole('heading', { name: en.billing.section })
      ).toBeVisible()
      expect(window.location.hash).toBe('')
    } else {
      expect(screen.getByRole('alert')).toHaveTextContent(
        en.premiumOffer.lastFree.accountChanged
      )
      expect(
        screen.queryByRole('heading', { name: en.billing.section })
      ).toBeNull()
      expect(screen.queryByRole('button')).toBeNull()
    }
  }
)

it('keeps the yearly selection through a failed config load and an explicit retry', async () => {
  const first = Promise.withResolvers<Response>()
  const retry = Promise.withResolvers<Response>()
  const fetchConfig = vi
    .fn()
    .mockReturnValueOnce(first.promise)
    .mockReturnValueOnce(retry.promise)
  vi.stubGlobal('fetch', fetchConfig)
  openSettings('/settings/plan?plan=yearly')

  expect(screen.getByRole('status', { name: en.common.loading })).toBeVisible()
  expect(router.replace).not.toHaveBeenCalled()
  await act(async () => first.resolve(new Response(null, { status: 503 })))
  expect(screen.getByRole('alert')).toHaveTextContent(en.common.errorMessage)
  expect(screen.queryByRole('status')).not.toBeInTheDocument()
  expect(fetchConfig).toHaveBeenCalledTimes(1)
  expect(router.replace).not.toHaveBeenCalled()

  fireEvent.click(screen.getByRole('button', { name: en.common.retry }))
  expect(screen.getByRole('status', { name: en.common.loading })).toBeVisible()
  await act(async () => retry.resolve(Response.json({ stripe_enabled: true })))

  expect(
    screen.getByRole('heading', { name: en.billing.section })
  ).toBeVisible()
  expect(screen.getAllByRole('button')[0]).toHaveAccessibleName(/yearly/i)
  expect(
    screen.queryByText(en.settings.cardCurrentUsage)
  ).not.toBeInTheDocument()
  expect(fetchConfig.mock.calls.map(([url]) => url)).toEqual([
    '/api/config',
    '/api/config',
  ])
  expect(router.replace).not.toHaveBeenCalled()
})

it('replaces the direct plan URL with the usage anchor once Stripe is known to be disabled', async () => {
  const config = Promise.withResolvers<Response>()
  vi.stubGlobal('fetch', vi.fn().mockReturnValue(config.promise))
  openSettings('/settings/plan?plan=yearly')

  expect(router.replace).not.toHaveBeenCalled()
  await act(async () =>
    config.resolve(Response.json({ stripe_enabled: false }))
  )
  expect(router.replace).toHaveBeenCalledWith('/settings/studies#usage')
  expect(screen.queryByRole('heading', { name: en.billing.section })).toBeNull()
})

it('keeps Preferences usable after a config failure and restores the Plan link on retry', async () => {
  useAuthStore.getState().setUser({
    id: 1,
    username: 'learner',
    displayName: 'Learner',
    role: 'user',
    conversation_max_duration: 900,
    conversation_inactivity_timeout: 60,
  })
  const fetchConfig = vi
    .fn()
    .mockResolvedValueOnce(new Response(null, { status: 503 }))
    .mockResolvedValueOnce(Response.json({ stripe_enabled: true }))
  vi.stubGlobal('fetch', fetchConfig)
  openSettings('/settings/preferences')

  expect(await screen.findByRole('alert')).toHaveTextContent(
    en.common.errorMessage
  )
  expect(screen.queryByRole('status')).not.toBeInTheDocument()
  expect(
    screen.queryByRole('link', { name: en.premiumOffer.planSection })
  ).not.toBeInTheDocument()
  expect(
    screen.getByRole('button', { name: en.settings.themeDark })
  ).toBeVisible()
  expect(fetchConfig).toHaveBeenCalledTimes(1)

  fireEvent.click(screen.getByRole('button', { name: en.common.retry }))
  expect(
    await screen.findByRole('link', { name: en.premiumOffer.planSection })
  ).toHaveAttribute('href', '/settings/plan')
  expect(screen.queryByRole('alert')).not.toBeInTheDocument()
  expect(fetchConfig).toHaveBeenCalledTimes(2)
  expect(router.replace).not.toHaveBeenCalled()
})
