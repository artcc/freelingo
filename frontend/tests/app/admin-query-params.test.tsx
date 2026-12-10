import { describe, expect, it, vi, beforeEach } from 'vitest'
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
