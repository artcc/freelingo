import { StrictMode } from 'react'
import {
  act,
  cleanup,
  fireEvent,
  render,
  screen,
  within,
} from '@testing-library/react'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

const navigation = vi.hoisted(() => ({ push: vi.fn(), replace: vi.fn() }))

vi.mock('next/navigation', () => ({
  useRouter: () => navigation,
  usePathname: () => window.location.pathname,
}))
vi.mock('next-intl', () => ({
  useTranslations: () => (key: string) => key,
  useLocale: () => 'en',
}))
vi.mock('@/components/LanguageSwitcher', () => ({ default: () => null }))
vi.mock('@/components/AuthAvatarImage', () => ({ AuthAvatarImage: () => null }))
vi.mock('@/components/ui/contact-form-modal', () => ({
  ContactFormModal: () => null,
}))
vi.mock('@/components/ui/loading-bar', () => ({ LoadingBar: () => null }))
vi.mock('@/components/ui/page-loading', () => ({
  PageLoading: () => <div>Restoring session</div>,
}))

import AppLayout from '@/app/(app)/layout'
import { TOUR_STORAGE_KEY } from '@/lib/onboarding-tour'
import { useAuthStore } from '@/store/auth'
import { useConfigStore } from '@/store/config'
import { useLoadingStore } from '@/store/loading'

const profile = {
  id: 7,
  username: 'learner',
  display_name: 'Learner',
  role: 'user',
  is_verified: true,
  marketing_email_opt_in: true,
  learning_goals: [],
  conversation_max_duration: 1800,
  conversation_inactivity_timeout: 180,
}

function json(value: unknown, status = 200) {
  return new Response(JSON.stringify(value), {
    status,
    headers: { 'Content-Type': 'application/json' },
  })
}

beforeEach(() => {
  window.history.replaceState(null, '', '/dashboard')
  vi.clearAllMocks()
  useAuthStore.setState({ accessToken: null, user: null })
  useConfigStore.setState({ loaded: true, stripeEnabled: false })
  useLoadingStore.setState({ count: 0 })
  localStorage.setItem(TOUR_STORAGE_KEY, '1')
  localStorage.setItem('fl_cookie_consent', 'accepted')
  vi.stubGlobal('fetch', vi.fn())
})

afterEach(() => {
  cleanup()
  vi.unstubAllGlobals()
})

describe('authenticated shell account actions', () => {
  const post = vi.fn<(signal?: AbortSignal | null) => Promise<Response>>()

  beforeEach(() => {
    post.mockReset()
    useAuthStore.getState().startSession('original-token')
    vi.mocked(fetch).mockImplementation(async (url, options) => {
      if (url === '/api/auth/me')
        return json({ ...profile, is_verified: false })
      if (
        options?.method === 'POST' &&
        (url === '/api/auth/resend-verification' || url === '/api/auth/logout')
      ) {
        return post(options.signal)
      }
      if (url === '/api/feedback/unread-summary')
        return json({ unread_count: 0 })
      throw new Error(`Unexpected request: ${String(url)}`)
    })
  })

  it('locks the shell logout dialog until the POST settles and allows a retry', async () => {
    const first = Promise.withResolvers<Response>()
    post.mockReturnValueOnce(first.promise).mockResolvedValueOnce(json({}))
    render(<AppLayout>Content</AppLayout>)
    fireEvent.click(await screen.findByRole('button', { name: 'logout' }))
    const dialog = within(screen.getByRole('alertdialog'))
    const confirm = dialog.getByRole('button', { name: 'logout' })
    fireEvent.click(confirm)
    fireEvent.click(confirm)
    fireEvent.keyDown(screen.getByRole('alertdialog'), { key: 'Escape' })
    expect(confirm).toHaveAttribute('aria-busy', 'true')
    expect(dialog.getByRole('button', { name: 'cancel' })).toBeDisabled()
    expect(post).toHaveBeenCalledTimes(1)
    expect(navigation.push).not.toHaveBeenCalled()
    await act(async () => first.reject(new Error('offline')))
    expect(dialog.getByRole('alert')).toHaveTextContent('errorMessage')
    expect(useAuthStore.getState().accessToken).toBe('original-token')
    await act(async () => fireEvent.click(confirm))
    expect(navigation.push).toHaveBeenCalledExactlyOnceWith('/login')
  })

  it('locks verification resend, reports HTTP and network failures, and confirms a successful retry', async () => {
    const first = Promise.withResolvers<Response>()
    post
      .mockReturnValueOnce(first.promise)
      .mockRejectedValueOnce(new Error('offline'))
      .mockResolvedValueOnce(json({}))
    render(<AppLayout>Content</AppLayout>)
    const resend = await screen.findByRole('button', {
      name: 'resendVerification',
    })
    fireEvent.click(resend)
    fireEvent.click(resend)
    expect(resend).toBeDisabled()
    expect(resend).toHaveAttribute('aria-busy', 'true')
    expect(post).toHaveBeenCalledTimes(1)
    await act(async () => first.resolve(json({}, 429)))
    expect(screen.getByRole('alert')).toHaveTextContent('errorMessage')
    await act(async () => fireEvent.click(resend))
    expect(screen.getByRole('alert')).toHaveTextContent('errorMessage')
    await act(async () => fireEvent.click(resend))
    expect(screen.getByText('verifyEmailSent')).toBeInTheDocument()
    expect(screen.queryByRole('alert')).not.toBeInTheDocument()
    expect(post).toHaveBeenCalledTimes(3)
  })

  it.each(['logout', 'resendVerification'])(
    'unlocks %s when its request times out without a response',
    async (name) => {
      render(<AppLayout>Content</AppLayout>)
      const trigger = await screen.findByRole('button', { name })
      if (name === 'logout') fireEvent.click(trigger)
      const button = screen.getByRole('button', { name })
      const deadline = new AbortController()
      post.mockImplementationOnce(
        (signal) =>
          new Promise((_, reject) => {
            signal?.addEventListener('abort', () => reject(signal.reason), {
              once: true,
            })
          })
      )
      const timeout = vi
        .spyOn(AbortSignal, 'timeout')
        .mockReturnValueOnce(deadline.signal)
      try {
        fireEvent.click(button)
        expect(button).toBeDisabled()
        expect(timeout).toHaveBeenCalledWith(20_000)
        await act(async () =>
          deadline.abort(new DOMException('Timed out', 'TimeoutError'))
        )
        expect(screen.getByRole('alert')).toHaveTextContent('errorMessage')
        expect(button).toBeEnabled()
        expect(post).toHaveBeenCalledTimes(1)
        expect(useAuthStore.getState().accessToken).toBe('original-token')
      } finally {
        timeout.mockRestore()
      }
    }
  )

  it('does not publish an earlier account’s resend result over a new request', async () => {
    const first = Promise.withResolvers<Response>()
    const second = Promise.withResolvers<Response>()
    post.mockReturnValueOnce(first.promise).mockReturnValueOnce(second.promise)
    render(<AppLayout>Content</AppLayout>)
    fireEvent.click(
      await screen.findByRole('button', { name: 'resendVerification' })
    )
    const owner = useAuthStore.getState().user!
    act(() => {
      useAuthStore.getState().startSession('new-session')
      useAuthStore.getState().setUser({ ...owner, id: owner.id + 1 })
    })
    const resend = screen.getByRole('button', { name: 'resendVerification' })
    fireEvent.click(resend)
    await act(async () => first.resolve(json({})))
    expect(resend).toBeDisabled()
    expect(screen.queryByText('verifyEmailSent')).not.toBeInTheDocument()
    await act(async () => second.resolve(json({})))
    expect(screen.getByText('verifyEmailSent')).toBeInTheDocument()
  })
})

describe('AppLayout session restoration after a full reload', () => {
  it.each([false, true])(
    'restores one rotated session and preserves the completed tour with StrictMode=%s',
    async (strict) => {
      let completeRefresh!: (response: Response) => void
      const pendingRefresh = new Promise<Response>((resolve) => {
        completeRefresh = resolve
      })
      let refreshRequests = 0
      vi.mocked(fetch).mockImplementation(async (url, options) => {
        if (url === '/api/auth/refresh') {
          refreshRequests++
          // The server consumes the old cookie before the browser receives its
          // replacement. A concurrent reuse can therefore legitimately get 401.
          if (refreshRequests === 1) return pendingRefresh
          return json({ detail: 'Invalid or expired refresh token' }, 401)
        }
        if (url === '/api/auth/me') {
          const headers = new Headers(options?.headers)
          return headers.get('Authorization') === 'Bearer restored-token'
            ? json(profile)
            : json({ detail: 'Unauthorized' }, 401)
        }
        if (url === '/api/feedback/unread-summary')
          return json({ unread_count: 0 })
        throw new Error(`Unexpected request: ${String(url)}`)
      })

      const layout = (
        <AppLayout>
          <div>Authenticated content</div>
        </AppLayout>
      )
      render(strict ? <StrictMode>{layout}</StrictMode> : layout)
      await act(async () => {
        completeRefresh(json({ access_token: 'restored-token' }))
      })

      expect.soft(refreshRequests).toBe(1)
      expect.soft(navigation.push).not.toHaveBeenCalled()
      expect.soft(useAuthStore.getState().accessToken).toBe('restored-token')
      expect.soft(useAuthStore.getState().user?.id).toBe(profile.id)
      expect
        .soft(useAuthStore.getState().user?.marketing_email_opt_in)
        .toBe(true)
      expect.soft(localStorage.getItem(TOUR_STORAGE_KEY)).toBe('1')
      expect.soft(localStorage.getItem('fl_cookie_consent')).toBe('accepted')
      expect(screen.getByText('Authenticated content')).toBeInTheDocument()
      expect(fetch).toHaveBeenCalledWith(
        '/api/auth/refresh',
        expect.objectContaining({
          method: 'POST',
          credentials: 'include',
        })
      )
    }
  )

  it.each([
    ['/dashboard', '/login'],
    ['/settings/account?ignored=1#privacy', '/login?from=account#privacy'],
    ['/settings/account#memories', '/login?from=account#memories'],
    ['/settings/account', '/login?from=account'],
  ])(
    'clears client authentication and routes from %s when the refresh cookie is invalid',
    async (path, target) => {
      window.history.replaceState(null, '', path)
      vi.mocked(fetch).mockImplementation(async (url) => {
        if (url === '/api/auth/refresh') {
          return json({ detail: 'Invalid or expired refresh token' }, 401)
        }
        if (url === '/api/feedback/unread-summary')
          return json({ unread_count: 0 })
        throw new Error(`Unexpected request: ${String(url)}`)
      })

      await act(async () => {
        render(
          <AppLayout>
            <div>Authenticated content</div>
          </AppLayout>
        )
      })

      expect(navigation.push).toHaveBeenCalledWith(target)
      expect(useAuthStore.getState().accessToken).toBeNull()
      expect(useAuthStore.getState().user).toBeNull()
      expect(localStorage.getItem(TOUR_STORAGE_KEY)).toBeNull()
      expect(localStorage.getItem('fl_cookie_consent')).toBe('accepted')
    }
  )

  it.each([true, false])(
    'exposes email consent and export only during onboarding (existing token: %s)',
    async (existingToken) => {
      window.history.replaceState(null, '', '/settings/account#privacy')
      if (existingToken) useAuthStore.getState().startSession('active-token')
      const unfinishedProfile = { ...profile, learning_goals: null }
      vi.mocked(fetch).mockImplementation(async (url, options) => {
        if (url === '/api/auth/refresh')
          return json({ access_token: 'restored' })
        if (url === '/api/auth/me' && options?.method === 'PATCH') {
          return json({ ...unfinishedProfile, marketing_email_opt_in: false })
        }
        if (url === '/api/auth/me') return json(unfinishedProfile)
        throw new Error(`Unexpected request: ${String(url)}`)
      })
      render(<AppLayout>Restricted content</AppLayout>)

      const checkbox = await screen.findByRole('checkbox')
      expect(checkbox).toBeChecked()
      expect(screen.queryByText('Restricted content')).not.toBeInTheDocument()
      expect(screen.getByRole('link')).toHaveAttribute('href', '/onboarding')
      fireEvent.click(screen.getByRole('button', { name: 'title' }))
      const dialog = within(screen.getByRole('dialog'))
      expect(dialog.getByLabelText('password')).toHaveAttribute(
        'autocomplete',
        'current-password'
      )
      fireEvent.click(dialog.getByRole('button', { name: 'cancel' }))
      await act(async () => fireEvent.click(checkbox))
      expect(fetch).toHaveBeenCalledWith(
        '/api/auth/me',
        expect.objectContaining({
          method: 'PATCH',
          body: JSON.stringify({ marketing_email_opt_in: false }),
        })
      )
      expect(checkbox).not.toBeChecked()
      expect(useAuthStore.getState().user).toMatchObject({
        marketing_email_opt_in: false,
        learning_goals: null,
      })
      expect(navigation.replace).not.toHaveBeenCalled()

      act(() => {
        window.history.replaceState(null, '', '/settings/account#memories')
        window.dispatchEvent(new HashChangeEvent('hashchange'))
      })
      expect(navigation.replace).toHaveBeenCalledWith('/onboarding')
      expect(screen.queryByRole('checkbox')).not.toBeInTheDocument()
      expect(screen.queryByRole('button', { name: 'title' })).toBeNull()
      expect(screen.queryByText('Restricted content')).not.toBeInTheDocument()
    }
  )

  it.each(['/settings/account', '/settings/plan', '/dashboard#privacy'])(
    'requires onboarding before mounting %s',
    async (path) => {
      window.history.replaceState(null, '', path)
      useAuthStore.getState().startSession('active-token')
      vi.mocked(fetch).mockResolvedValueOnce(
        json({ ...profile, learning_goals: null })
      )
      await act(async () => {
        render(<AppLayout>Restricted content</AppLayout>)
      })
      expect(navigation.replace).toHaveBeenCalledWith('/onboarding')
      expect(screen.queryByRole('checkbox')).not.toBeInTheDocument()
      expect(screen.queryByRole('button', { name: 'title' })).toBeNull()
      expect(screen.queryByText('Restricted content')).not.toBeInTheDocument()
    }
  )

  it.each([200, 401])(
    'ignores a refresh response with status %s after unmount',
    async (status) => {
      let complete!: (response: Response) => void
      vi.mocked(fetch).mockReturnValue(
        new Promise<Response>((resolve) => {
          complete = resolve
        })
      )
      const { unmount } = render(
        <AppLayout>
          <div>Authenticated content</div>
        </AppLayout>
      )
      unmount()

      await act(async () => {
        complete(
          status === 200
            ? json({ access_token: 'obsolete-token' })
            : json({ detail: 'Invalid refresh token' }, status)
        )
      })

      expect(fetch).toHaveBeenCalledTimes(1)
      expect(useAuthStore.getState().accessToken).toBeNull()
      expect(useAuthStore.getState().user).toBeNull()
      expect(navigation.push).not.toHaveBeenCalled()
      expect(localStorage.getItem(TOUR_STORAGE_KEY)).toBe('1')
    }
  )

  it('shares a pending rotation across an actual unmount and remount', async () => {
    let complete!: (response: Response) => void
    const pending = new Promise<Response>((resolve) => {
      complete = resolve
    })
    vi.mocked(fetch).mockImplementation(async (url) => {
      if (url === '/api/auth/refresh') return pending
      if (url === '/api/auth/me') return json(profile)
      if (url === '/api/feedback/unread-summary')
        return json({ unread_count: 0 })
      throw new Error(`Unexpected request: ${String(url)}`)
    })
    const first = render(
      <AppLayout>
        <div>Previous page</div>
      </AppLayout>
    )
    first.unmount()
    render(
      <AppLayout>
        <div>Current page</div>
      </AppLayout>
    )

    await act(async () => {
      complete(json({ access_token: 'restored-token' }))
    })

    expect(
      vi.mocked(fetch).mock.calls.filter(([url]) => url === '/api/auth/refresh')
    ).toHaveLength(1)
    expect(
      vi.mocked(fetch).mock.calls.filter(([url]) => url === '/api/auth/me')
    ).toHaveLength(1)
    expect(useAuthStore.getState().accessToken).toBe('restored-token')
    expect(screen.getByText('Current page')).toBeInTheDocument()
    expect(navigation.push).not.toHaveBeenCalled()
    expect(localStorage.getItem(TOUR_STORAGE_KEY)).toBe('1')
  })

  it.each([200, 401, 503])(
    'ignores an obsolete profile response with status %s',
    async (status) => {
      useAuthStore.setState({ accessToken: 'previous-token' })
      let complete!: (response: Response) => void
      vi.mocked(fetch).mockReturnValue(
        new Promise<Response>((resolve) => {
          complete = resolve
        })
      )
      const { unmount } = render(
        <AppLayout>
          <div>Previous page</div>
        </AppLayout>
      )
      unmount()
      expect(vi.mocked(fetch).mock.calls[0][1]?.signal?.aborted).toBe(true)
      useAuthStore.setState({ accessToken: 'current-token' })

      await act(async () => {
        complete(json(profile, status))
      })

      expect(useAuthStore.getState().accessToken).toBe('current-token')
      expect(useAuthStore.getState().user).toBeNull()
      expect(navigation.push).not.toHaveBeenCalled()
      expect(navigation.replace).not.toHaveBeenCalled()
      expect(localStorage.getItem(TOUR_STORAGE_KEY)).toBe('1')
      expect(fetch).toHaveBeenCalledTimes(1)
    }
  )

  it.each([200, 401])(
    'preserves a newer session when an initializer refresh finishes with %s',
    async (status) => {
      let complete!: (response: Response) => void
      vi.mocked(fetch).mockReturnValue(
        new Promise<Response>((resolve) => {
          complete = resolve
        })
      )
      const { unmount } = render(
        <AppLayout>
          <div>Previous page</div>
        </AppLayout>
      )
      unmount()
      useAuthStore.getState().startSession('current-token')
      await act(async () =>
        complete(
          status === 200
            ? json({ access_token: 'obsolete-token' })
            : json({}, status)
        )
      )
      expect(useAuthStore.getState().accessToken).toBe('current-token')
      expect(navigation.push).not.toHaveBeenCalled()
      expect(localStorage.getItem(TOUR_STORAGE_KEY)).toBe('1')
      expect(fetch).toHaveBeenCalledTimes(1)
    }
  )
})
