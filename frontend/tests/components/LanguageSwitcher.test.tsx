import { describe, it, expect, vi, beforeEach } from 'vitest'
import { act, render, screen, fireEvent, waitFor } from '@testing-library/react'
import React from 'react'
import LanguageSwitcher from '@/components/LanguageSwitcher'
import { useLanguageStore } from '@/store/language'
import { SUPPORTED_TARGET_LANGUAGES } from '@/lib/target-languages'
import { useAuthStore } from '@/store/auth'

vi.mock('next-intl', () => ({
  useTranslations: () => (key: string) => key,
}))

vi.mock('next/image', () => ({
  default: function MockImage(
    props: React.ImgHTMLAttributes<HTMLImageElement> & {
      unoptimized?: boolean
      priority?: boolean
    }
  ) {
    const { unoptimized, priority, ...imgProps } = props
    void unoptimized
    void priority
    return React.createElement('img', imgProps)
  },
}))

const mockRefresh = vi.fn()
vi.mock('next/navigation', () => ({
  useRouter: () => ({ refresh: mockRefresh }),
}))

vi.mock('@/lib/api', () => ({
  apiFetch: vi.fn(),
}))

function seedStore(
  overrides: Partial<ReturnType<typeof useLanguageStore.getState>> = {}
) {
  useLanguageStore.setState({
    activeLanguage: SUPPORTED_TARGET_LANGUAGES[0],
    userLanguages: [
      {
        target_language: 'en-US',
        is_active: true,
        plan: {
          id: 1,
          cefr_level: 'B1',
          progress_day: 42,
          total_days: 48,
          completion_pct: 87.5,
        },
        progress: {
          total_xp: 12500,
          current_streak: 23,
          lessons_completed: 38,
        },
      },
    ],
    supportedLanguages: SUPPORTED_TARGET_LANGUAGES,
    availableLanguageCodes: ['en-US', 'en-GB', 'es-ES', 'it-IT', 'pt-PT'],
    isSwitching: false,
    needsRefresh: false,
    fetchLanguages: vi.fn().mockResolvedValue(true),
    switchLanguage: vi.fn().mockResolvedValue(true),
    addLanguage: vi.fn().mockResolvedValue(true),
    removeLanguage: vi.fn().mockResolvedValue(true),
    ...overrides,
  })
}

describe('LanguageSwitcher', () => {
  beforeEach(() => {
    vi.clearAllMocks()
    seedStore()
  })

  it('renders the active language name', () => {
    render(<LanguageSwitcher />)
    expect(screen.getByText('en-US')).toBeDefined()
  })

  it('disables both the selector and open choices during a global switch', () => {
    useLanguageStore.setState({
      userLanguages: [
        {
          target_language: 'en-US',
          is_active: true,
          plan: null,
          progress: null,
        },
        {
          target_language: 'de-DE',
          is_active: false,
          plan: null,
          progress: null,
        },
      ],
    })
    render(<LanguageSwitcher />)
    fireEvent.click(screen.getByRole('button'))
    act(() => useLanguageStore.setState({ isSwitching: true }))
    for (const button of screen.getAllByRole('button')) {
      expect(button).toBeDisabled()
      fireEvent.click(button)
    }
    expect(useLanguageStore.getState().switchLanguage).not.toHaveBeenCalled()
  })

  it('renders a loading skeleton when no active language', () => {
    useLanguageStore.setState({ activeLanguage: null })
    const { container } = render(<LanguageSwitcher />)
    expect(container.querySelector('.animate-pulse')).toBeTruthy()
    expect(screen.getByRole('status')).toHaveAccessibleName('loading')
    expect(screen.getByRole('status')).toHaveClass('motion-reduce:animate-none')
  })

  it('reconciles a stale snapshot without reporting an error', async () => {
    const fetchLanguages = vi.fn().mockResolvedValue(true)
    seedStore({ needsRefresh: true, fetchLanguages })
    render(<LanguageSwitcher />)
    await waitFor(() => expect(fetchLanguages).toHaveBeenCalledTimes(2))
    expect(screen.queryByRole('alert')).toBeNull()
    expect(screen.queryByRole('button', { name: 'retry' })).toBeNull()
    expect(useLanguageStore.getState().switchLanguage).not.toHaveBeenCalled()
  })

  it('reports a failed reconciliation and retries the lookup', async () => {
    const fetchLanguages = vi
      .fn()
      .mockResolvedValueOnce(true)
      .mockResolvedValueOnce(false)
      .mockResolvedValueOnce(true)
    seedStore({ needsRefresh: true, fetchLanguages })
    render(<LanguageSwitcher />)
    fireEvent.click(await screen.findByRole('button', { name: 'retry' }))
    await waitFor(() => expect(fetchLanguages).toHaveBeenCalledTimes(3))
    expect(useLanguageStore.getState().switchLanguage).not.toHaveBeenCalled()
  })

  it('uses a fresh summary loaded by another consumer after its own lookup failed', async () => {
    const fetchLanguages = vi.fn().mockResolvedValue(false)
    seedStore({
      availableLanguageCodes: [],
      fetchLanguages,
    })
    render(<LanguageSwitcher />)
    await waitFor(() => expect(fetchLanguages).toHaveBeenCalledOnce())
    expect(screen.getByRole('button')).toBeDisabled()

    act(() => {
      useLanguageStore.setState({
        availableLanguageCodes: ['en-US', 'es-ES'],
      })
    })
    expect(screen.getByRole('button')).toBeEnabled()
    fireEvent.click(screen.getByRole('button'))
    expect(screen.getByRole('link', { name: 'addLanguage' })).toBeVisible()
  })

  it('shows an initial lookup failure and retries without treating it as an empty account', async () => {
    const fetchLanguages = vi
      .fn()
      .mockResolvedValueOnce(false)
      .mockImplementationOnce(async () => {
        useLanguageStore.setState({
          activeLanguage: SUPPORTED_TARGET_LANGUAGES[0],
        })
        return true
      })
    seedStore({ activeLanguage: null, fetchLanguages })
    render(<LanguageSwitcher />)
    expect(await screen.findByRole('alert')).toHaveTextContent('errorMessage')
    expect(screen.queryByRole('status')).toBeNull()
    expect(screen.queryByText('noLanguages')).toBeNull()
    fireEvent.click(screen.getByRole('button', { name: 'retry' }))
    expect(await screen.findByText('en-US')).toBeInTheDocument()
    expect(screen.queryByRole('alert')).toBeNull()
  })

  it.each([true, false])(
    'finishes a successful lookup without an active language (empty=%s)',
    async (empty) => {
      seedStore({
        activeLanguage: null,
        ...(empty ? { userLanguages: [] } : {}),
      })
      render(<LanguageSwitcher />)
      expect(await screen.findByRole('link')).toHaveTextContent(
        empty ? 'noLanguages' : 'selectLanguage'
      )
      expect(screen.getByRole('link')).toHaveAttribute(
        'href',
        '/settings/studies#languages'
      )
      expect(screen.queryByRole('status')).toBeNull()
      expect(screen.queryByRole('alert')).toBeNull()
    }
  )

  it('ignores completion from an obsolete session and cancels the consumer wait on exit', async () => {
    let resolveOld!: (ok: boolean) => void
    let resolveCurrent!: (ok: boolean) => void
    const fetchLanguages = vi
      .fn()
      .mockReturnValueOnce(
        new Promise<boolean>((resolve) => {
          resolveOld = resolve
        })
      )
      .mockReturnValueOnce(
        new Promise<boolean>((resolve) => {
          resolveCurrent = resolve
        })
      )
    seedStore({ activeLanguage: null, fetchLanguages })
    const view = render(<LanguageSwitcher />)
    const oldSignal = fetchLanguages.mock.calls[0][0] as AbortSignal
    act(() => useAuthStore.getState().startSession('another-account'))
    expect(oldSignal.aborted).toBe(true)
    await act(async () => {
      resolveOld(false)
    })
    expect(screen.getByRole('status')).toBeInTheDocument()
    expect(screen.queryByRole('alert')).toBeNull()
    view.unmount()
    expect((fetchLanguages.mock.calls[1][0] as AbortSignal).aborted).toBe(true)
    await act(async () => {
      resolveCurrent(false)
    })
    expect(screen.queryByRole('alert')).toBeNull()
  })

  it('hides the previous account’s language and level during a failed lookup', async () => {
    const lookup = Promise.withResolvers<boolean>()
    const { userLanguages } = useLanguageStore.getState()
    seedStore({
      userLanguages: [
        ...userLanguages,
        {
          target_language: 'es-ES',
          is_active: false,
          plan: null,
          progress: null,
        },
      ],
      fetchLanguages: vi
        .fn()
        .mockResolvedValueOnce(true)
        .mockReturnValueOnce(lookup.promise),
    })
    render(<LanguageSwitcher />)
    fireEvent.click(screen.getByRole('button'))
    expect(screen.getByText('B1')).toBeVisible()

    act(() => {
      useAuthStore.getState().logout()
      useAuthStore.getState().startSession('new-account')
    })
    expect(screen.getByRole('status')).toBeVisible()
    expect(screen.queryByText('en-US')).toBeNull()
    expect(screen.queryByText('B1')).toBeNull()
    await act(async () => lookup.resolve(false))
    expect(screen.getByRole('alert')).toBeVisible()
    expect(screen.queryByText('en-US')).toBeNull()
    expect(screen.queryByText('B1')).toBeNull()
  })

  it('offers the add form below the only study language when another is enabled', async () => {
    render(<LanguageSwitcher />)
    const button = screen.getByRole('button')
    await waitFor(() => expect(button).toBeEnabled())
    fireEvent.click(button)
    expect(screen.getByRole('button', { pressed: true })).toBeVisible()
    expect(screen.getByRole('link', { name: 'addLanguage' })).toHaveAttribute(
      'href',
      '/settings/studies?addLanguage=1#languages'
    )
    expect(useLanguageStore.getState().addLanguage).not.toHaveBeenCalled()
  })

  it('keeps a single language as an indicator if no other supported language is enabled', async () => {
    seedStore({ availableLanguageCodes: ['en-US', 'unknown'] })
    await act(async () => {
      render(<LanguageSwitcher />)
    })
    expect(screen.getByRole('button')).toBeDisabled()
    expect(screen.queryByRole('link')).toBeNull()
  })

  it('keeps switching available but hides the add link when all enabled languages are owned', async () => {
    const codes = ['en-US', 'es-ES']
    seedStore({
      availableLanguageCodes: codes,
      userLanguages: codes.map((target_language, index) => ({
        target_language,
        is_active: index === 0,
        plan: null,
        progress: null,
      })),
    })
    await act(async () => {
      render(<LanguageSwitcher />)
    })
    fireEvent.click(screen.getByRole('button'))
    expect(screen.getByRole('button', { name: 'es-ES' })).toBeVisible()
    expect(screen.queryByRole('link', { name: 'addLanguage' })).toBeNull()
  })

  it('opens dropdown when multiple languages exist', async () => {
    useLanguageStore.setState({
      userLanguages: [
        {
          target_language: 'en-US',
          is_active: true,
          plan: {
            id: 1,
            cefr_level: 'B1',
            progress_day: 42,
            total_days: 48,
            completion_pct: 87.5,
          },
          progress: {
            total_xp: 12500,
            current_streak: 23,
            lessons_completed: 38,
          },
        },
        {
          target_language: 'es-ES',
          is_active: false,
          plan: {
            id: 2,
            cefr_level: 'A1',
            progress_day: 3,
            total_days: 40,
            completion_pct: 7.5,
          },
          progress: { total_xp: 850, current_streak: 3, lessons_completed: 3 },
        },
      ],
    })

    render(<LanguageSwitcher />)
    const button = screen.getByRole('button')
    fireEvent.click(button)

    expect(button).toHaveAttribute('aria-expanded', 'true')
    expect(
      await screen.findByRole('link', { name: 'addLanguage' })
    ).toBeVisible()
    expect(
      screen.getByRole('button', { name: /es-ES/, pressed: false })
    ).toBeVisible()
    const active = screen.getByRole('button', { pressed: true })
    fireEvent.keyDown(active, { key: 'Escape' })
    expect(button).toHaveFocus()
    expect(button).toHaveAttribute('aria-expanded', 'false')
  })

  it('shows CEFR level in dropdown items', () => {
    useLanguageStore.setState({
      userLanguages: [
        {
          target_language: 'en-US',
          is_active: true,
          plan: {
            id: 1,
            cefr_level: 'B1',
            progress_day: 42,
            total_days: 48,
            completion_pct: 87.5,
          },
          progress: {
            total_xp: 12500,
            current_streak: 23,
            lessons_completed: 38,
          },
        },
        {
          target_language: 'es-ES',
          is_active: false,
          plan: {
            id: 2,
            cefr_level: 'A1',
            progress_day: 3,
            total_days: 40,
            completion_pct: 7.5,
          },
          progress: { total_xp: 850, current_streak: 3, lessons_completed: 3 },
        },
      ],
    })

    render(<LanguageSwitcher />)
    const button = screen.getByRole('button')
    fireEvent.click(button)

    expect(screen.getByText('A1')).toBeDefined()
  })

  it('shows checkmark on active language in dropdown', () => {
    useLanguageStore.setState({
      userLanguages: [
        {
          target_language: 'en-US',
          is_active: true,
          plan: {
            id: 1,
            cefr_level: 'B1',
            progress_day: 42,
            total_days: 48,
            completion_pct: 87.5,
          },
          progress: {
            total_xp: 12500,
            current_streak: 23,
            lessons_completed: 38,
          },
        },
        {
          target_language: 'es-ES',
          is_active: false,
          plan: {
            id: 2,
            cefr_level: 'A1',
            progress_day: 3,
            total_days: 40,
            completion_pct: 7.5,
          },
          progress: { total_xp: 850, current_streak: 3, lessons_completed: 3 },
        },
      ],
    })

    render(<LanguageSwitcher />)
    const button = screen.getByRole('button')
    fireEvent.click(button)

    expect(screen.getByText('✓')).toBeDefined()
  })

  it('calls switchLanguage and shows toast on switch', async () => {
    const mockSwitch = vi.fn().mockResolvedValue(true)
    useLanguageStore.setState({
      userLanguages: [
        {
          target_language: 'en-US',
          is_active: true,
          plan: {
            id: 1,
            cefr_level: 'B1',
            progress_day: 42,
            total_days: 48,
            completion_pct: 87.5,
          },
          progress: {
            total_xp: 12500,
            current_streak: 23,
            lessons_completed: 38,
          },
        },
        {
          target_language: 'es-ES',
          is_active: false,
          plan: {
            id: 2,
            cefr_level: 'A1',
            progress_day: 3,
            total_days: 40,
            completion_pct: 7.5,
          },
          progress: { total_xp: 850, current_streak: 3, lessons_completed: 3 },
        },
      ],
      switchLanguage: mockSwitch,
    })

    render(<LanguageSwitcher />)
    const button = screen.getByRole('button')
    fireEvent.click(button)

    const spanishBtn = screen.getByText('es-ES')
    fireEvent.click(spanishBtn)

    await waitFor(() => {
      expect(mockSwitch).toHaveBeenCalledWith('es-ES')
    })
  })

  it('calls router.refresh after successful language switch', async () => {
    const mockSwitch = vi.fn().mockResolvedValue(true)
    useLanguageStore.setState({
      userLanguages: [
        {
          target_language: 'en-US',
          is_active: true,
          plan: {
            id: 1,
            cefr_level: 'B1',
            progress_day: 42,
            total_days: 48,
            completion_pct: 87.5,
          },
          progress: {
            total_xp: 12500,
            current_streak: 23,
            lessons_completed: 38,
          },
        },
        {
          target_language: 'es-ES',
          is_active: false,
          plan: {
            id: 2,
            cefr_level: 'A1',
            progress_day: 3,
            total_days: 40,
            completion_pct: 7.5,
          },
          progress: { total_xp: 850, current_streak: 3, lessons_completed: 3 },
        },
      ],
      switchLanguage: mockSwitch,
    })

    mockRefresh.mockClear()
    render(<LanguageSwitcher />)
    const button = screen.getByRole('button')
    fireEvent.click(button)

    const spanishBtn = screen.getByText('es-ES')
    fireEvent.click(spanishBtn)

    await waitFor(() => {
      expect(mockRefresh).toHaveBeenCalled()
    })
  })

  it('announces loading while switching', () => {
    useLanguageStore.setState({
      isSwitching: true,
      userLanguages: [
        {
          target_language: 'en-US',
          is_active: true,
          plan: {
            id: 1,
            cefr_level: 'B1',
            progress_day: 42,
            total_days: 48,
            completion_pct: 87.5,
          },
          progress: {
            total_xp: 12500,
            current_streak: 23,
            lessons_completed: 38,
          },
        },
        {
          target_language: 'es-ES',
          is_active: false,
          plan: {
            id: 2,
            cefr_level: 'A1',
            progress_day: 3,
            total_days: 40,
            completion_pct: 7.5,
          },
          progress: { total_xp: 850, current_streak: 3, lessons_completed: 3 },
        },
      ],
    })

    render(<LanguageSwitcher />)
    expect(
      screen.getByRole('button', { name: 'loading', busy: true })
    ).toBeDisabled()
  })

  it('calls fetchLanguages on mount', () => {
    const mockFetch = vi.fn().mockResolvedValue(undefined)
    seedStore({ fetchLanguages: mockFetch })

    render(<LanguageSwitcher />)
    expect(mockFetch).toHaveBeenCalled()
  })
})
