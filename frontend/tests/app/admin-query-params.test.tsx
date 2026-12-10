import { beforeEach, describe, expect, it, vi } from 'vitest'
import {
  act,
  fireEvent,
  render,
  screen,
  waitFor,
  within,
} from '@testing-library/react'
import React from 'react'

const { mockApiFetch, mockSearchParams, navigationState } = vi.hoisted(() => ({
  mockApiFetch: vi.fn(),
  mockSearchParams: new URLSearchParams(),
  navigationState: { pathname: '/admin' },
}))

vi.mock('next-intl', () => {
  const translate = (key: string) => key
  return { useLocale: () => 'en', useTranslations: () => translate }
})

vi.mock('next/link', () => ({
  default: ({
    href,
    children,
    ...props
  }: React.AnchorHTMLAttributes<HTMLAnchorElement>) =>
    React.createElement('a', { href: String(href), ...props }, children),
}))

vi.mock('next/navigation', () => ({
  usePathname: () => navigationState.pathname,
  useSearchParams: () => mockSearchParams,
}))

vi.mock('@/lib/api', () => ({
  apiFetch: mockApiFetch,
}))

import AdminFeedbackPage from '@/app/(app)/admin/feedback/page'
import AdminUsersPage from '@/app/(app)/admin/users/page'
import { useAuthStore } from '@/store/auth'
import { useConfigStore } from '@/store/config'
import { useLanguageStore } from '@/store/language'

function jsonResponse(data: unknown, status = 200) {
  return new Response(JSON.stringify(data), {
    status,
    headers: { 'Content-Type': 'application/json' },
  })
}

describe('admin page query params', () => {
  beforeEach(() => {
    mockApiFetch.mockReset()
    for (const key of Array.from(mockSearchParams.keys())) {
      mockSearchParams.delete(key)
    }
    navigationState.pathname = '/admin'
    useAuthStore.setState({
      accessToken: 'test-token',
      user: {
        id: 1,
        username: 'admin',
        displayName: 'Admin',
        email: 'admin@example.com',
        native_language: 'en',
        ui_locale: 'en',
        role: 'admin',
        avatar: null,
        is_verified: true,
        bio: null,
        learning_goals: [],
        conversation_max_duration: 30,
        conversation_inactivity_timeout: 3,
        subscription_status: 'active',
        subscription_ends_at: null,
      },
    })
    useConfigStore.setState({ maintenanceMode: false, stripeEnabled: true })
    useLanguageStore.setState({ availableLanguageCodes: [] })
  })

  it('initializes admin feedback filters from URL search params', async () => {
    navigationState.pathname = '/admin/feedback'
    mockSearchParams.set('type', 'bug')
    mockSearchParams.set('status', 'pending')
    mockSearchParams.set('sort', 'votes')
    mockApiFetch.mockResolvedValue(
      jsonResponse({ items: [], total: 0, skip: 0, limit: 20 })
    )

    render(<AdminFeedbackPage />)

    await waitFor(() => expect(mockApiFetch).toHaveBeenCalled())
    const url = String(mockApiFetch.mock.calls[0][0])
    expect(url).toContain('/api/feedback?')
    expect(url).toContain('type=bug')
    expect(url).toContain('status=pending')
    expect(url).toContain('sort=votes')
    expect(
      mockApiFetch.mock.calls.some(([path]) =>
        String(path).startsWith('/api/admin/analytics')
      )
    ).toBe(false)
  })

  it('initializes admin users filters from URL search params', async () => {
    navigationState.pathname = '/admin/users'
    mockSearchParams.set('subscription', 'past_due')
    mockSearchParams.set('role', 'user')
    mockSearchParams.set('is_active', 'false')
    mockSearchParams.set('q', 'blocked')
    mockApiFetch.mockImplementation(async (url: string) => {
      if (url === '/api/admin/stats') {
        return jsonResponse({
          users_active: 41,
          subscriptions_active: 7,
          subscriptions_trialing: 3,
          users_total: 53,
        })
      }
      if (url.startsWith('/api/admin/users?')) {
        return jsonResponse({ items: [], total: 0, skip: 0, limit: 10 })
      }
      return jsonResponse({ maintenance_mode: false })
    })

    render(<AdminUsersPage />)

    await waitFor(() => expect(mockApiFetch).toHaveBeenCalled())
    const usersCall = mockApiFetch.mock.calls.find(([url]) =>
      String(url).startsWith('/api/admin/users?')
    )
    expect(usersCall).toBeDefined()
    const url = String(usersCall![0])
    expect(url).toContain('q=blocked')
    expect(url).toContain('subscription=past_due')
    expect(url).toContain('role=user')
    expect(url).toContain('is_active=false')
    const active = await screen.findByText('41')
    const subscribed = screen.getByText('7')
    const total = screen.getByText('53')
    expect(active.parentElement).toHaveTextContent('userMetricsActive')
    expect(subscribed.parentElement).toHaveTextContent('userMetricsSubscribed')
    expect(total.parentElement).toHaveTextContent('userMetricsTotal')
    expect(active).toAppearBefore(subscribed)
    expect(subscribed).toAppearBefore(total)
  })

  it('hides and ignores subscription filtering when Stripe is disabled', async () => {
    navigationState.pathname = '/admin/users'
    mockSearchParams.set('subscription', 'past_due')
    useConfigStore.setState({ stripeEnabled: false })
    mockApiFetch.mockImplementation(async (url: string) =>
      url === '/api/admin/stats'
        ? jsonResponse({
            users_active: 1,
            subscriptions_active: 0,
            users_total: 1,
          })
        : jsonResponse({
            items: [
              {
                id: 2,
                username: 'ada',
                email: 'ada@example.com',
                display_name: 'Ada',
                role: 'user',
                native_language: 'en',
                is_active: true,
                subscription_status: 'active',
              },
            ],
            total: 1,
            skip: 0,
            limit: 10,
          })
    )

    render(<AdminUsersPage />)

    await waitFor(() =>
      expect(screen.getAllByText('Ada').length).toBeGreaterThan(0)
    )
    const usersCalls = mockApiFetch.mock.calls.filter(([url]) =>
      String(url).startsWith('/api/admin/users?')
    )
    expect(usersCalls.length).toBeGreaterThan(0)
    expect(
      usersCalls.every(([url]) => !String(url).includes('subscription='))
    ).toBe(true)
    expect(screen.queryByLabelText('subscriptionFilter')).toBeNull()
    expect(screen.queryByText('fieldSubscription')).toBeNull()
    expect(screen.queryByText('statusActive')).toBeNull()
  })

  it('separates native and study codes in user creation', async () => {
    navigationState.pathname = '/admin/users'
    mockApiFetch.mockImplementation(async () =>
      jsonResponse({ items: [], total: 0, skip: 0, limit: 10 })
    )
    render(<AdminUsersPage />)
    fireEvent.click(
      await screen.findByRole('button', { name: 'createUserBtn' })
    )
    const native = within(screen.getByLabelText('fieldNativeLanguage'))
    const target = within(screen.getByLabelText('fieldTargetLanguage'))
    for (const code of ['zh-Hans', 'zh-Hant', 'ja', 'ko', 'cs']) {
      expect(native.getByRole('option', { name: code })).toHaveValue(code)
      expect(target.queryByRole('option', { name: code })).toBeNull()
    }
    for (const code of ['zh-CN', 'ja-JP', 'ko-KR', 'cs-CZ']) {
      expect(target.getByRole('option', { name: code })).toHaveValue(code)
      expect(native.queryByRole('option', { name: code })).toBeNull()
    }
  })

  it('does not repeat account creation when a failed response has an unknown outcome', async () => {
    const pending = Promise.withResolvers<Response>()
    const listRefresh = Promise.withResolvers<Response>()
    const create = vi
      .fn()
      .mockReturnValueOnce(pending.promise)
      .mockResolvedValueOnce(jsonResponse({}, 201))
    mockApiFetch.mockImplementation(
      async (url: string, options?: RequestInit) => {
        if (options?.method === 'POST') return create()
        if (
          url.startsWith('/api/admin/users?') &&
          create.mock.calls.length === 1
        ) {
          return listRefresh.promise
        }
        return jsonResponse({ items: [], total: 0 })
      }
    )
    render(<AdminUsersPage />)
    const trigger = await screen.findByRole('button', { name: 'createUserBtn' })
    fireEvent.click(trigger)
    const modal = await screen.findByRole('dialog', { name: 'createUser' })
    expect(modal).toHaveAccessibleDescription('createUserSheetDesc')
    const dialog = within(modal)
    const username = dialog.getByLabelText('fieldUsername')
    await waitFor(() => expect(username).toHaveFocus())
    fireEvent.change(username, { target: { value: 'ada' } })
    fireEvent.change(dialog.getByLabelText('fieldEmail'), {
      target: { value: 'ada@example.com' },
    })
    fireEvent.change(dialog.getByLabelText('fieldPassword'), {
      target: { value: 'fixture-password' },
    })
    fireEvent.change(dialog.getByLabelText('fieldDisplayName'), {
      target: { value: 'Ada' },
    })
    const submit = dialog.getByRole('button', { name: 'submitCreate' })
    const deadline = new AbortController()
    const timeout = vi
      .spyOn(AbortSignal, 'timeout')
      .mockReturnValueOnce(deadline.signal)
    fireEvent.click(submit)
    expect(timeout).toHaveBeenCalledWith(20_000)
    expect(mockApiFetch).toHaveBeenCalledWith(
      '/api/admin/users',
      expect.objectContaining({ signal: deadline.signal })
    )
    expect(dialog.getByRole('heading', { name: 'createUser' })).toHaveFocus()
    for (const control of modal.querySelectorAll('input, select, button')) {
      expect(control).toBeDisabled()
    }
    fireEvent.click(submit)
    fireEvent.keyDown(modal, { key: 'Escape' })
    expect(modal).toBeVisible()
    expect(create).toHaveBeenCalledTimes(1)

    await act(async () => pending.resolve(jsonResponse({}, 500)))
    expect(dialog.getByRole('alert')).toHaveTextContent('submissionUnknown')
    expect(username).toBeDisabled()
    expect(username).toHaveValue('ada')
    expect(dialog.queryByRole('button', { name: 'submitCreate' })).toBeNull()
    expect(create).toHaveBeenCalledTimes(1)
    await act(async () =>
      listRefresh.resolve(jsonResponse({ items: [], total: 0 }))
    )
    fireEvent.click(dialog.getAllByRole('button', { name: 'cancel' }).at(-1)!)
    await waitFor(() => expect(modal).not.toBeInTheDocument())
    await waitFor(() => expect(trigger).toHaveFocus())
  })

  it('returns focus to Create User after dismissing a directly opened form', async () => {
    const previousUrl = window.location.href
    window.history.replaceState(null, '', '/admin/users?create=1')
    try {
      mockApiFetch.mockImplementation(async () =>
        jsonResponse({ items: [], total: 0 })
      )
      render(<AdminUsersPage />)
      const dialog = await screen.findByRole('dialog', { name: 'createUser' })
      await waitFor(() =>
        expect(within(dialog).getByLabelText('fieldUsername')).toHaveFocus()
      )
      fireEvent.keyDown(dialog, { key: 'Escape' })
      await waitFor(() => expect(dialog).not.toBeInTheDocument())
      await waitFor(() =>
        expect(
          screen.getByRole('button', { name: 'createUserBtn' })
        ).toHaveFocus()
      )
    } finally {
      window.history.replaceState(null, '', previousUrl)
    }
  })

  it('recovers after a failed deactivation and closes the retried confirmation before the list refresh settles', async () => {
    navigationState.pathname = '/admin/users'
    const pending = Promise.withResolvers<Response>()
    mockApiFetch.mockImplementation(
      async (url: string, options?: RequestInit) => {
        if (options?.method === 'PATCH') return pending.promise
        if (url === '/api/admin/stats') {
          return jsonResponse({
            users_total: 1,
            users_active: 1,
            subscriptions_active: 0,
          })
        }
        return jsonResponse({
          items: [
            {
              id: 2,
              username: 'ada',
              display_name: 'Ada',
              email: 'ada@example.com',
              role: 'user',
              native_language: 'en',
              is_active: true,
              subscription_status: 'none',
            },
          ],
          total: 1,
        })
      }
    )
    render(<AdminUsersPage />)
    const [trigger] = await screen.findAllByRole('button', {
      name: 'deactivate',
    })
    fireEvent.click(trigger)
    const dialog = within(screen.getByRole('alertdialog'))
    const confirm = dialog.getByRole('button', { name: 'deactivate' })
    fireEvent.click(confirm)
    expect(confirm).toBeDisabled()
    expect(trigger).toBeDisabled()
    expect(dialog.getByRole('button', { name: 'cancel' })).toBeDisabled()
    fireEvent.click(confirm)
    const updates = mockApiFetch.mock.calls.filter(
      ([, options]) => options?.method === 'PATCH'
    )
    expect(updates).toHaveLength(1)
    await act(async () => pending.reject(new Error('offline')))
    expect(screen.queryByRole('alertdialog')).not.toBeInTheDocument()
    expect(screen.getByText('updateUserError')).toBeVisible()
    expect(trigger).toBeEnabled()

    const refresh = Promise.withResolvers<Response>()
    mockApiFetch.mockImplementation(
      async (url: string, options?: RequestInit) => {
        if (options?.method === 'PATCH') return jsonResponse({})
        if (url.startsWith('/api/admin/users?')) return refresh.promise
        return jsonResponse({
          users_total: 1,
          users_active: 0,
          subscriptions_active: 0,
        })
      }
    )
    fireEvent.click(trigger)
    fireEvent.click(
      within(screen.getByRole('alertdialog')).getByRole('button', {
        name: 'deactivate',
      })
    )
    await waitFor(() => expect(screen.queryByRole('alertdialog')).toBeNull())
    expect(trigger).toBeDisabled()
    await act(async () => refresh.reject(new Error('offline')))
    expect(screen.getByText('usersLoadError')).toBeVisible()
    expect(trigger).toHaveAccessibleName('activate')
    expect(trigger).toBeEnabled()
  })

  it('unlocks the active-user confirmation after its request deadline', async () => {
    navigationState.pathname = '/admin/users'
    const pending = Promise.withResolvers<Response>()
    const deadline = new AbortController()
    const calls: Array<[string, RequestInit | undefined]> = []
    const user = {
      id: 2,
      username: 'ada',
      display_name: 'Ada',
      email: 'ada@example.com',
      role: 'user',
      native_language: 'en',
      is_active: true,
      subscription_status: 'none',
    }
    mockApiFetch.mockImplementation(
      async (url: string, options?: RequestInit) => {
        calls.push([url, options])
        if (options?.method === 'PATCH')
          return calls.filter(([, request]) => request?.method === 'PATCH')
            .length === 1
            ? pending.promise
            : jsonResponse({})
        if (url === '/api/admin/stats') {
          return jsonResponse({
            users_total: 1,
            users_active: 1,
            subscriptions_active: 0,
          })
        }
        if (url.startsWith('/api/admin/users?'))
          return jsonResponse({ items: [user], total: 1 })
        return jsonResponse({})
      }
    )
    const timeout = vi
      .spyOn(AbortSignal, 'timeout')
      .mockReturnValueOnce(deadline.signal)
    try {
      render(<AdminUsersPage />)
      const [trigger] = await screen.findAllByRole('button', {
        name: 'deactivate',
      })
      fireEvent.click(trigger)
      const dialog = within(screen.getByRole('alertdialog'))
      const confirm = dialog.getByRole('button', { name: 'deactivate' })
      fireEvent.click(confirm)
      expect(timeout).toHaveBeenCalledWith(20_000)
      expect(confirm).toBeDisabled()

      await act(async () => {
        deadline.abort(new DOMException('Timed out', 'TimeoutError'))
        pending.reject(deadline.signal.reason)
      })
      expect(await screen.findByText('updateUserError')).toBeVisible()
      expect(screen.queryByRole('alertdialog')).toBeNull()
      expect(trigger).toBeEnabled()

      fireEvent.click(trigger)
      fireEvent.click(
        within(screen.getByRole('alertdialog')).getByRole('button', {
          name: 'deactivate',
        })
      )
      await waitFor(() => expect(screen.queryByRole('alertdialog')).toBeNull())
      expect(
        calls
          .filter(([, request]) => request?.method === 'PATCH')
          .map(([, request]) => JSON.parse(String(request?.body)))
      ).toEqual([{ is_active: false }, { is_active: false }])
    } finally {
      timeout.mockRestore()
    }
  })

  it('unlocks admin actions when a newer filtered list finishes before the post-activation refresh', async () => {
    navigationState.pathname = '/admin/users'
    const patch = Promise.withResolvers<Response>()
    const staleRefresh = Promise.withResolvers<Response>()
    const filteredRefresh = Promise.withResolvers<Response>()
    let patchStarted = false
    let staleRefreshCalls = 0
    let filteredRefreshCalls = 0
    const users = [
      {
        id: 2,
        username: 'ada',
        display_name: 'Ada',
        email: 'ada@example.com',
        role: 'user',
        native_language: 'en',
        is_active: true,
        subscription_status: 'none',
      },
    ]
    mockApiFetch.mockImplementation(
      async (url: string, options?: RequestInit) => {
        if (options?.method === 'PATCH') {
          patchStarted = true
          return patch.promise
        }
        if (url === '/api/admin/stats') {
          return jsonResponse({
            users_total: 1,
            users_active: 1,
            subscriptions_active: 0,
          })
        }
        if (url.startsWith('/api/admin/users?')) {
          if (url.includes('is_active=false')) {
            filteredRefreshCalls += 1
            return filteredRefresh.promise
          }
          if (!patchStarted) return jsonResponse({ items: users, total: 1 })
          staleRefreshCalls += 1
          return staleRefresh.promise
        }
        return jsonResponse({})
      }
    )
    render(<AdminUsersPage />)
    const [deactivate] = await screen.findAllByRole('button', {
      name: 'deactivate',
    })
    fireEvent.click(deactivate)
    fireEvent.click(
      within(screen.getByRole('alertdialog')).getByRole('button', {
        name: 'deactivate',
      })
    )
    await act(async () => patch.resolve(jsonResponse({})))
    await waitFor(() => expect(staleRefreshCalls).toBe(1))

    fireEvent.change(screen.getByLabelText('statusFilter'), {
      target: { value: 'false' },
    })
    await waitFor(() => expect(filteredRefreshCalls).toBe(1))
    await act(async () =>
      filteredRefresh.resolve(jsonResponse({ items: [], total: 0 }))
    )
    expect(await screen.findByText('noUsers')).toBeVisible()
    expect(screen.getByRole('button', { name: 'inviteBtn' })).toBeEnabled()

    await act(async () =>
      staleRefresh.resolve(jsonResponse({ items: users, total: 1 }))
    )
    expect(screen.queryByText('Ada')).toBeNull()
    expect(screen.getByRole('button', { name: 'inviteBtn' })).toBeEnabled()
  })

  it('ignores stale unfiltered responses when Stripe config enables a URL filter', async () => {
    navigationState.pathname = '/admin/users'
    mockSearchParams.set('subscription', 'past_due')
    useConfigStore.setState({ stripeEnabled: false })
    const unfilteredResolvers: Array<(response: Response) => void> = []
    const filteredResolvers: Array<(response: Response) => void> = []
    mockApiFetch.mockImplementation(
      (url: string) =>
        new Promise<Response>((resolve) => {
          if (url === '/api/admin/stats') {
            resolve(
              jsonResponse({
                users_active: 1,
                subscriptions_active: 0,
                users_total: 1,
              })
            )
          } else if (url.includes('subscription=past_due')) {
            filteredResolvers.push(resolve)
          } else {
            unfilteredResolvers.push(resolve)
          }
        })
    )

    render(<AdminUsersPage />)

    await waitFor(() => expect(unfilteredResolvers.length).toBeGreaterThan(0))
    act(() => useConfigStore.setState({ stripeEnabled: true }))
    await waitFor(() => expect(filteredResolvers.length).toBeGreaterThan(0))

    await act(async () => {
      for (const resolve of filteredResolvers) {
        resolve(
          jsonResponse({
            items: [
              {
                id: 3,
                username: 'filtered',
                email: 'filtered@example.com',
                display_name: 'Filtered User',
                role: 'user',
                native_language: 'en',
                is_active: true,
                subscription_status: 'past_due',
              },
            ],
            total: 1,
            skip: 0,
            limit: 10,
          })
        )
      }
    })
    await waitFor(() =>
      expect(screen.getAllByText('Filtered User').length).toBeGreaterThan(0)
    )

    await act(async () => {
      for (const resolve of unfilteredResolvers) {
        resolve(
          jsonResponse({
            items: [
              {
                id: 4,
                username: 'stale',
                email: 'stale@example.com',
                display_name: 'Stale User',
                role: 'user',
                native_language: 'en',
                is_active: true,
                subscription_status: 'active',
              },
            ],
            total: 1,
            skip: 0,
            limit: 10,
          })
        )
      }
    })

    expect(screen.queryByText('Stale User')).toBeNull()
    expect(screen.getAllByText('Filtered User').length).toBeGreaterThan(0)
  })
})
