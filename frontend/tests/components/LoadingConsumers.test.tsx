import {
  act,
  cleanup,
  fireEvent,
  render,
  screen,
  waitFor,
  within,
} from '@testing-library/react'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import { UsageLimitsSection } from '@/components/settings/UsageLimitsSection'
import { StudyLanguagesSection as MyLanguagesPage } from '@/components/settings/StudyLanguagesSection'
import SettingsLayout from '@/app/(app)/settings/layout'
import PricingSection from '@/components/billing/PricingSection'
import { useAuthStore } from '@/store/auth'
import { useConfigStore } from '@/store/config'
import { useLanguageStore } from '@/store/language'

const mocks = vi.hoisted(() => ({
  apiFetch: vi.fn(),
  subscription: vi.fn(),
  push: vi.fn(),
}))
vi.mock('next/navigation', () => ({
  useRouter: () => ({ push: mocks.push }),
  usePathname: () => '/settings/studies',
  useSearchParams: () => new URLSearchParams(window.location.search),
}))
vi.mock('@/lib/api', () => ({
  apiFetch: mocks.apiFetch,
  restoreAccessToken: vi.fn(),
}))
vi.mock('@/lib/landing-subscription', () => ({
  getLandingSubscriptionState: mocks.subscription,
}))
vi.mock('next-intl', () => ({
  useLocale: () => 'es',
  useTranslations: () => (key: string) => key,
}))

function deferred<T>() {
  let resolve!: (value: T) => void
  const promise = new Promise<T>((done) => {
    resolve = done
  })
  return { promise, resolve }
}

const quota = {
  sessions_this_week: 2,
  sessions_limit: 5,
  sessions_unlimited: false,
  minutes_today: 10,
  minutes_limit: 30,
  time_unlimited: false,
  minutes_this_week: 20,
  weekly_minutes_limit: 60,
  weekly_minutes_unlimited: false,
  tokens_this_month: 1000,
  tokens_monthly_limit: 5000,
  tokens_unlimited: false,
}
const json = (body: unknown, status = 200) =>
  new Response(JSON.stringify(body), { status })
const pricingProps = {
  allowRegistration: true,
  stripeEnabled: true,
  hasSession: true,
  trialDays: 0,
  priceMonthly: 10,
  priceYearly: 100,
  totalPriceMonthly: 0,
  totalPriceYearly: 0,
}

beforeEach(() => {
  vi.resetAllMocks()
  useAuthStore.getState().startSession('token')
  useLanguageStore.setState({
    activeLanguage: null,
    userLanguages: [],
    availableLanguageCodes: [],
    needsRefresh: false,
    isSwitching: false,
    fetchLanguages: vi.fn().mockResolvedValue(true),
  })
})
afterEach(() => {
  cleanup()
  vi.useRealTimers()
})

describe('Usage limits loading', () => {
  it.each(['http', 'network', 'empty'])(
    'shows a local error and retries after %s failure',
    async (failure) => {
      if (failure === 'http')
        mocks.apiFetch.mockResolvedValueOnce(
          json({ detail: 'unavailable' }, 503)
        )
      else if (failure === 'empty')
        mocks.apiFetch.mockResolvedValueOnce(json(null))
      else mocks.apiFetch.mockRejectedValueOnce(new Error('offline'))
      mocks.apiFetch.mockResolvedValueOnce(json(quota))
      render(<UsageLimitsSection />)
      expect(screen.getByRole('status')).toHaveTextContent('loading')
      expect(screen.getByText('sectionUsageLimits')).toBeInTheDocument()
      expect(await screen.findByRole('alert')).toHaveTextContent('errorMessage')
      expect(screen.queryByRole('status')).toBeNull()
      expect(screen.queryByText('quotaHint')).toBeNull()
      fireEvent.click(screen.getByRole('button', { name: 'retry' }))
      expect(await screen.findByText('quotaHint')).toBeInTheDocument()
      expect(screen.queryByRole('alert')).toBeNull()
    }
  )

  it('bounds the read, ignores a late body and permits retry', async () => {
    vi.useFakeTimers()
    const body = deferred<unknown>()
    mocks.apiFetch.mockResolvedValueOnce({ ok: true, json: () => body.promise })
    render(<UsageLimitsSection />)
    await act(async () => {
      await Promise.resolve()
    })
    const signal = mocks.apiFetch.mock.calls[0][1].signal as AbortSignal
    await act(async () => {
      vi.advanceTimersByTime(20_000)
    })
    expect(signal.aborted).toBe(true)
    expect(screen.getByRole('alert')).toBeInTheDocument()
    mocks.apiFetch.mockResolvedValueOnce(json(quota))
    await act(async () => {
      fireEvent.click(screen.getByRole('button', { name: 'retry' }))
    })
    await act(async () => {
      body.resolve({ ...quota, sessions_this_week: 99 })
    })
    expect(screen.queryByRole('alert')).toBeNull()
    expect(screen.getByText('quotaHint')).toBeInTheDocument()
    expect(screen.queryByText(/99/)).toBeNull()
  })

  it('cancels on unmount and clears the read deadline', async () => {
    vi.useFakeTimers()
    const response = deferred<Response>()
    mocks.apiFetch.mockReturnValueOnce(response.promise)
    const view = render(<UsageLimitsSection />)
    const signal = mocks.apiFetch.mock.calls[0][1].signal as AbortSignal
    view.unmount()
    expect(signal.aborted).toBe(true)
    expect(vi.getTimerCount()).toBe(0)
    await act(async () => {
      response.resolve(json(quota))
    })
    expect(screen.queryByText('quotaHint')).toBeNull()
  })
})

describe('Language settings loading', () => {
  function seedLanguages() {
    useLanguageStore.setState({
      userLanguages: [
        {
          target_language: 'en-GB',
          is_active: true,
          plan: null,
          progress: null,
        },
        {
          target_language: 'es-ES',
          is_active: false,
          plan: null,
          progress: null,
        },
      ],
      availableLanguageCodes: ['en-GB', 'es-ES', 'fr-FR'],
    })
  }

  it.each([true, false])(
    'opens the linked add form only if a language is available (%s)',
    async (available) => {
      seedLanguages()
      if (!available)
        useLanguageStore.setState({ availableLanguageCodes: ['es-ES'] })
      const lookup = deferred<boolean>()
      const addLanguage = vi.fn()
      useLanguageStore.setState({
        fetchLanguages: () => lookup.promise,
        addLanguage,
      })
      const previousUrl = window.location.href
      try {
        window.history.replaceState(
          null,
          '',
          '/settings/studies?addLanguage=1#languages'
        )
        const view = render(<MyLanguagesPage />)
        expect(screen.queryByRole('dialog')).toBeNull()
        await act(async () => lookup.resolve(true))
        if (available) {
          const dialog = within(screen.getByRole('dialog'))
          const french = dialog.getByRole('radio', { name: 'fr-FR' })
          expect(french).not.toBeChecked()
          fireEvent.click(french)
          expect(french).toBeChecked()
          fireEvent.click(dialog.getByRole('button', { name: 'cancel' }))

          window.history.pushState(
            null,
            '',
            '/settings/studies?addLanguage=1#languages'
          )
          view.rerender(<MyLanguagesPage />)
          const reopened = within(await screen.findByRole('dialog'))
          expect(
            reopened.getByRole('radio', { name: 'fr-FR' })
          ).not.toBeChecked()
          fireEvent.click(reopened.getByRole('button', { name: 'cancel' }))
        }
        expect(screen.queryByRole('dialog')).toBeNull()
        expect(window.location.search).toBe('')
        expect(window.location.hash).toBe('#languages')
        expect(addLanguage).not.toHaveBeenCalled()
      } finally {
        window.history.replaceState(null, '', previousUrl)
      }
    }
  )

  it('locks all mutations for stale snapshots but still allows refreshing', async () => {
    seedLanguages()
    render(<MyLanguagesPage />)
    const remove = await screen.findByRole('button', {
      name: /removeLanguage: es-ES/,
    })
    expect(screen.getByRole('link', { name: /viewDetails/ })).toHaveAttribute(
      'href',
      '/plan'
    )
    act(() => useLanguageStore.setState({ needsRefresh: true }))
    expect(remove).toBeDisabled()
    expect(screen.getByRole('button', { name: 'switchTo' })).toBeDisabled()
    expect(screen.getByRole('button', { name: /addLanguage/ })).toBeDisabled()
    expect(screen.getByRole('button', { name: 'retry' })).toBeEnabled()
    act(() =>
      useLanguageStore.setState({ needsRefresh: false, isSwitching: true })
    )
    expect(remove).toBeDisabled()
    expect(screen.getByRole('button', { name: /addLanguage/ })).toBeDisabled()
  })

  it('requires a destructive confirmation and prevents repeated deletion', async () => {
    seedLanguages()
    const deletion = deferred<boolean>()
    const removeLanguage = vi.fn(() => deletion.promise)
    useLanguageStore.setState({ removeLanguage })
    render(<MyLanguagesPage />)
    fireEvent.click(
      await screen.findByRole('button', { name: /removeLanguage: es-ES/ })
    )
    const dialog = within(screen.getByRole('alertdialog'))
    const confirm = dialog.getByRole('button', { name: 'removeConfirmButton' })
    const cancel = dialog.getByRole('button', { name: 'cancel' })
    await waitFor(() => expect(cancel).toHaveFocus())
    expect(confirm).toHaveClass('fl-btn-danger')
    expect(removeLanguage).not.toHaveBeenCalled()
    fireEvent.click(confirm)
    expect(confirm).toBeDisabled()
    expect(cancel).toBeDisabled()
    fireEvent.click(confirm)
    expect(removeLanguage).toHaveBeenCalledExactlyOnceWith('es-ES')
    await act(async () => deletion.resolve(true))
    expect(screen.queryByRole('alertdialog')).toBeNull()
  })

  it('locks the selected language and cancellation while adding, then opens Assessment even if reconciliation is pending', async () => {
    seedLanguages()
    const addition = deferred<boolean>()
    const addLanguage = vi.fn(() => addition.promise)
    useLanguageStore.setState({ addLanguage })
    render(<MyLanguagesPage />)
    fireEvent.click(await screen.findByRole('button', { name: /addLanguage/ }))
    const dialog = within(screen.getByRole('dialog'))
    const option = dialog.getByRole('radio', { name: 'fr-FR' })
    fireEvent.click(option)
    const confirm = dialog.getByRole('button', { name: 'addLanguage' })
    fireEvent.click(confirm)
    expect(option).toBeDisabled()
    expect(confirm).toBeDisabled()
    expect(dialog.getByRole('button', { name: 'cancel' })).toBeDisabled()
    fireEvent.keyDown(document, { key: 'Escape' })
    expect(screen.getByRole('dialog')).toBeInTheDocument()
    fireEvent.click(confirm)
    expect(addLanguage).toHaveBeenCalledExactlyOnceWith('fr-FR')
    await act(async () => {
      useLanguageStore.setState({ needsRefresh: true })
      addition.resolve(true)
    })
    expect(screen.queryByRole('dialog')).toBeNull()
    expect(screen.getByRole('button', { name: /addLanguage/ })).toBeDisabled()
    expect(screen.getByRole('button', { name: 'retry' })).toBeEnabled()
    expect(mocks.push).toHaveBeenCalledWith('/assessment')
  })

  it('keeps the selection and allows another submission after a definite rejection', async () => {
    seedLanguages()
    const addLanguage = vi
      .fn()
      .mockResolvedValueOnce(false)
      .mockResolvedValueOnce(true)
    useLanguageStore.setState({ addLanguage })
    render(<MyLanguagesPage />)
    fireEvent.click(await screen.findByRole('button', { name: /addLanguage/ }))
    const dialog = within(
      screen.getByRole('dialog', { name: 'selectLanguage' })
    )
    const option = dialog.getByRole('radio', { name: 'fr-FR' })
    fireEvent.click(option)
    fireEvent.click(dialog.getByRole('button', { name: 'addLanguage' }))
    expect(await dialog.findByRole('alert')).toHaveTextContent('errorMessage')
    expect(option).toBeChecked()
    expect(mocks.push).not.toHaveBeenCalled()
    fireEvent.click(dialog.getByRole('button', { name: 'retry' }))
    await waitFor(() => expect(mocks.push).toHaveBeenCalledWith('/assessment'))
    expect(addLanguage.mock.calls).toEqual([['fr-FR'], ['fr-FR']])
  })

  it.each(['fr-FR', 'en-GB'])(
    'retries an uncertain addition through GET and checks the recovered active language (%s)',
    async (activeCode) => {
      const { addLanguage, fetchLanguages } = useLanguageStore.getInitialState()
      useLanguageStore.setState({ addLanguage, fetchLanguages })
      const summary = (code: string) =>
        json({
          languages: [{ target_language: code, is_active: true }],
          all_supported_languages: ['en-GB', 'fr-FR'],
        })
      mocks.apiFetch
        .mockResolvedValueOnce(summary('en-GB'))
        .mockRejectedValueOnce(new Error('lost POST response'))
        .mockRejectedValueOnce(new Error('summary unavailable'))
        .mockResolvedValueOnce(summary(activeCode))

      render(<MyLanguagesPage />)
      fireEvent.click(
        await screen.findByRole('button', { name: /addLanguage/ })
      )
      const dialog = within(
        screen.getByRole('dialog', { name: 'selectLanguage' })
      )
      const option = dialog.getByRole('radio', { name: 'fr-FR' })
      fireEvent.click(option)
      fireEvent.click(dialog.getByRole('button', { name: 'addLanguage' }))
      expect(await dialog.findByRole('alert')).toHaveTextContent('errorMessage')
      expect(option).toBeChecked()
      expect(option).toBeDisabled()
      expect(mocks.push).not.toHaveBeenCalled()
      await act(async () => {
        fireEvent.click(dialog.getByRole('button', { name: 'retry' }))
      })
      const methods = mocks.apiFetch.mock.calls.map(
        ([, init]) => init.method ?? 'GET'
      )
      expect(methods).toEqual(['GET', 'POST', 'GET', 'GET'])
      if (activeCode === 'fr-FR') {
        expect(mocks.push).toHaveBeenCalledWith('/assessment')
      } else {
        expect(mocks.push).not.toHaveBeenCalled()
        expect(dialog.getByRole('alert')).toBeVisible()
        expect(option).toBeChecked()
        expect(option).toBeEnabled()
      }
    }
  )

  it('keeps the heading and navigation visible and distinguishes a failed read from an empty account', async () => {
    const fetchLanguages = vi
      .fn()
      .mockResolvedValueOnce(false)
      .mockResolvedValueOnce(true)
    useLanguageStore.setState({ fetchLanguages })
    useConfigStore.setState({ loaded: true })
    const { container } = render(
      <SettingsLayout>
        <MyLanguagesPage />
      </SettingsLayout>
    )
    expect(screen.getByRole('heading', { name: 'studies' })).toBeVisible()
    expect(
      screen.getByRole('link', { name: 'accountPrivacy' })
    ).toHaveAttribute('href', '/settings/account')
    expect(screen.getByRole('status')).toBeInTheDocument()
    expect(container.querySelector('.h-dvh')).toBeNull()
    await screen.findByRole('alert')
    expect(screen.queryByText('noLanguages')).toBeNull()
    fireEvent.click(screen.getByRole('button', { name: 'retry' }))
    expect(await screen.findByText('noLanguages')).toBeInTheDocument()
    expect(screen.queryByRole('alert')).toBeNull()
  })

  it('discards a previous session completion while the current read remains pending', async () => {
    const oldRead = deferred<boolean>()
    const currentRead = deferred<boolean>()
    const fetchLanguages = vi
      .fn()
      .mockReturnValueOnce(oldRead.promise)
      .mockReturnValueOnce(currentRead.promise)
    useLanguageStore.setState({ fetchLanguages })
    const view = render(<MyLanguagesPage />)
    const oldSignal = fetchLanguages.mock.calls[0][0] as AbortSignal
    act(() => useAuthStore.getState().startSession('new-account'))
    expect(oldSignal.aborted).toBe(true)
    await act(async () => {
      oldRead.resolve(false)
    })
    expect(screen.getByRole('status')).toBeInTheDocument()
    expect(screen.queryByRole('alert')).toBeNull()
    await act(async () => {
      currentRead.resolve(true)
    })
    expect(screen.getByText('noLanguages')).toBeInTheDocument()
    view.unmount()
    expect((fetchLanguages.mock.calls[1][0] as AbortSignal).aborted).toBe(true)
  })
})

describe('Landing pricing lookup', () => {
  it('skips the authenticated lookup while Stripe is disabled', async () => {
    const view = render(
      <PricingSection {...pricingProps} stripeEnabled={false} />
    )
    expect(mocks.subscription).not.toHaveBeenCalled()
    expect(screen.queryByRole('status')).toBeNull()
    mocks.subscription.mockResolvedValueOnce({
      subscribed: false,
      paymentRecovery: true,
      trialUsed: false,
    })
    view.rerender(<PricingSection {...pricingProps} />)
    expect(
      await screen.findByRole('button', { name: 'updatePayment' })
    ).toBeVisible()
    expect(mocks.subscription).toHaveBeenCalledOnce()
    expect(mocks.apiFetch).not.toHaveBeenCalled()
  })

  it('reserves only its section while the session lookup is pending', async () => {
    const lookup = deferred<{ subscribed: boolean; trialUsed: boolean }>()
    mocks.subscription.mockReturnValueOnce(lookup.promise)
    const { container } = render(
      <>
        <a href="/about">About</a>
        <PricingSection {...pricingProps} />
      </>
    )
    expect(screen.getByRole('link', { name: 'About' })).toBeVisible()
    expect(screen.getByRole('status').closest('section')).toHaveClass(
      'min-h-80'
    )
    expect(container.querySelector('.fixed, .h-dvh, [inert]')).toBeNull()
    expect(screen.queryByText('pricingTitle')).toBeNull()
    await act(async () => {
      lookup.resolve({ subscribed: true, trialUsed: true })
    })
    expect(screen.queryByRole('status')).toBeNull()
    expect(screen.queryByText('pricingTitle')).toBeNull()
  })

  it('ignores an obsolete subscribed response and waits for the current session', async () => {
    const oldLookup = deferred<{ subscribed: boolean; trialUsed: boolean }>()
    const newLookup = deferred<{ subscribed: boolean; trialUsed: boolean }>()
    mocks.subscription
      .mockReturnValueOnce(oldLookup.promise)
      .mockReturnValueOnce(newLookup.promise)
    render(<PricingSection {...pricingProps} />)
    act(() => useAuthStore.getState().startSession('new-account'))
    await act(async () => {
      oldLookup.resolve({ subscribed: true, trialUsed: true })
    })
    expect(screen.getByRole('status')).toBeInTheDocument()
    await act(async () => {
      newLookup.resolve({ subscribed: false, trialUsed: false })
    })
    expect(screen.getByText('pricingTitle')).toBeInTheDocument()
    expect(screen.queryByRole('status')).toBeNull()
  })

  it('ignores a session lookup after unmount', async () => {
    const lookup = deferred<{ subscribed: boolean; trialUsed: boolean }>()
    mocks.subscription.mockReturnValueOnce(lookup.promise)
    const view = render(<PricingSection {...pricingProps} />)
    view.unmount()
    await act(async () => {
      lookup.resolve({ subscribed: false, trialUsed: false })
    })
    expect(screen.queryByText('pricingTitle')).toBeNull()
  })
})
