import { act, fireEvent, render, screen, waitFor } from '@testing-library/react'
import { beforeEach, describe, expect, it, vi } from 'vitest'

import { DashboardAnnouncement } from '@/components/dashboard/DashboardAnnouncement'
import { useAuthStore, type User } from '@/store/auth'
import { useConfigStore } from '@/store/config'

const mockApiFetch = vi.hoisted(() => vi.fn())
const currentLocale = vi.hoisted(() => ({ value: 'es' }))

vi.mock('@/lib/api', () => ({ apiFetch: mockApiFetch }))
vi.mock('next-intl', () => ({
  useLocale: () => currentLocale.value,
  useTranslations: () => (key: string) => {
    if (key === 'announcementDismiss') return 'Cerrar anuncio'
    if (key === 'announcementDismissError') return 'No se pudo cerrar'
    return key
  },
}))

const user = {
  id: 1,
  username: 'learner',
  displayName: 'Learner',
  role: 'user',
  conversation_max_duration: 300,
  conversation_inactivity_timeout: 30,
  dismissed_dashboard_banner_revision: null,
} satisfies User

describe('DashboardAnnouncement', () => {
  beforeEach(() => {
    currentLocale.value = 'es'
    mockApiFetch.mockReset()
    useAuthStore.setState({ user })
    useConfigStore.setState({
      dashboardBanner: {
        revision: 7,
        translations: {
          en: { title: 'News', subtitle: 'Today', description: 'English' },
          es: {
            title: 'Novedades',
            subtitle: 'Hoy',
            description: '<strong>Texto sin HTML</strong>',
          },
        },
      },
    })
  })

  it('uses the current locale and hides after the exact revision is dismissed', async () => {
    mockApiFetch.mockResolvedValue(new Response(null, { status: 204 }))
    render(<DashboardAnnouncement />)

    expect(screen.getByText('Novedades')).toBeInTheDocument()
    expect(
      screen.getByText('<strong>Texto sin HTML</strong>')
    ).toBeInTheDocument()
    expect(document.querySelector('strong')).not.toBeInTheDocument()

    fireEvent.click(screen.getByRole('button', { name: 'Cerrar anuncio' }))

    await waitFor(() =>
      expect(mockApiFetch).toHaveBeenCalledWith(
        '/api/dashboard-banner/dismiss',
        expect.objectContaining({
          method: 'PUT',
          body: JSON.stringify({ revision: 7 }),
        })
      )
    )
    await waitFor(() =>
      expect(screen.queryByText('Novedades')).not.toBeInTheDocument()
    )
    expect(
      useAuthStore.getState().user?.dismissed_dashboard_banner_revision
    ).toBe(7)
  })

  it.each([204, 500])(
    'ignores a previous session’s dismissal (%s)',
    async (status) => {
      const request = Promise.withResolvers<Response>()
      mockApiFetch.mockReturnValueOnce(request.promise)
      render(<DashboardAnnouncement />)
      const button = screen.getByRole('button', { name: 'Cerrar anuncio' })
      fireEvent.click(button)
      expect(button).toBeDisabled()
      act(() => {
        useAuthStore.getState().startSession('next-session')
        useAuthStore.getState().setUser({ ...user, id: 2 })
      })
      expect(button).toBeEnabled()
      await act(async () => request.resolve(new Response(null, { status })))
      expect(screen.getByText('Novedades')).toBeVisible()
      expect(screen.queryByRole('alert')).not.toBeInTheDocument()
      expect(
        useAuthStore.getState().user?.dismissed_dashboard_banner_revision
      ).toBeNull()
    }
  )

  it('remains visible and reports a compact error when dismissal fails', async () => {
    mockApiFetch.mockResolvedValue(new Response(null, { status: 500 }))
    render(<DashboardAnnouncement />)

    fireEvent.click(screen.getByRole('button', { name: 'Cerrar anuncio' }))

    expect(await screen.findByRole('alert')).toHaveTextContent(
      'No se pudo cerrar'
    )
    expect(screen.getByText('Novedades')).toBeInTheDocument()
    expect(
      useAuthStore.getState().user?.dismissed_dashboard_banner_revision
    ).toBeNull()
  })

  it.each(['zh-Hans', 'zh-Hant', 'ja', 'ko', 'cs'])(
    'shows the English text of a legacy announcement in the %s interface',
    (locale) => {
      currentLocale.value = locale
      render(<DashboardAnnouncement />)
      expect(screen.getByText('News')).toBeVisible()
      expect(screen.getByText('News').closest('[lang]')).toHaveAttribute(
        'lang',
        'en'
      )
    }
  )

  it('does not substitute Simplified Chinese for a missing Traditional translation', () => {
    currentLocale.value = 'zh-Hant'
    useConfigStore.setState({
      dashboardBanner: {
        revision: 1,
        translations: {
          'zh-Hans': { title: '简讯', subtitle: '今天', description: '内容' },
          'zh-Hant': null,
        },
      },
    })
    render(<DashboardAnnouncement />)
    expect(screen.queryByRole('heading')).not.toBeInTheDocument()
  })

  it.each([
    ['zh-Hant', '簡訊'],
    ['ja', 'お知らせ'],
    ['ko', '공지사항'],
    ['cs', 'Oznámení'],
  ])('prefers the exact %s text to other translations', (locale, title) => {
    currentLocale.value = locale
    useConfigStore.setState({
      dashboardBanner: {
        revision: 1,
        translations: {
          en: { title: 'News', subtitle: 'Today', description: 'English' },
          'zh-Hans': { title: '简讯', subtitle: '今天', description: '内容' },
          'zh-Hant': { title: '簡訊', subtitle: '今天', description: '內容' },
          ja: { title: 'お知らせ', subtitle: '今日', description: '詳細' },
          ko: { title: '공지사항', subtitle: '오늘', description: '상세 내용' },
          cs: {
            title: 'Oznámení',
            subtitle: 'Dnes',
            description: 'Podrobnosti',
          },
        },
      },
    })
    render(<DashboardAnnouncement />)
    expect(
      screen.getByRole('heading', { name: title }).closest('[lang]')
    ).toHaveAttribute('lang', locale)
  })

  it('does not render when the user dismissed the current revision', () => {
    useAuthStore.setState({
      user: { ...user, dismissed_dashboard_banner_revision: 7 },
    })

    render(<DashboardAnnouncement />)

    expect(screen.queryByText('Novedades')).not.toBeInTheDocument()
  })
})
