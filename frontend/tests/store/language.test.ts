import { describe, it, expect, beforeEach, vi } from 'vitest'
import { useLanguageStore } from '@/store/language'
import { SUPPORTED_TARGET_LANGUAGES } from '@/lib/target-languages'
import { useAuthStore } from '@/store/auth'

vi.mock('@/lib/api', () => ({
  apiFetch: vi.fn(),
}))

import { apiFetch } from '@/lib/api'

const mockApiFetch = vi.mocked(apiFetch)

function mockResponse(body: unknown, ok = true, status = 200): Response {
  return {
    ok,
    status,
    json: async () => body,
    headers: new Headers(),
  } as Response
}

describe('useLanguageStore — initial state', () => {
  beforeEach(() => {
    useLanguageStore.setState({
      activeLanguage: null,
      userLanguages: [],
      supportedLanguages: SUPPORTED_TARGET_LANGUAGES,
      availableLanguageCodes: [],
      isSwitching: false,
    })
    vi.clearAllMocks()
  })

  it('starts with null activeLanguage', () => {
    expect(useLanguageStore.getState().activeLanguage).toBeNull()
  })

  it('starts with empty userLanguages', () => {
    expect(useLanguageStore.getState().userLanguages).toEqual([])
  })

  it('starts with supportedLanguages preloaded', () => {
    expect(useLanguageStore.getInitialState().supportedLanguages).toEqual(
      SUPPORTED_TARGET_LANGUAGES
    )
  })

  it('starts with empty availableLanguageCodes', () => {
    expect(useLanguageStore.getState().availableLanguageCodes).toEqual([])
  })

  it('starts with isSwitching false', () => {
    expect(useLanguageStore.getState().isSwitching).toBe(false)
  })
})

describe('useLanguageStore — fetchLanguages', () => {
  beforeEach(() => {
    useLanguageStore.setState({
      activeLanguage: null,
      userLanguages: [],
      supportedLanguages: SUPPORTED_TARGET_LANGUAGES,
      availableLanguageCodes: [],
      isSwitching: false,
      needsRefresh: false,
    })
    vi.clearAllMocks()
  })

  const fullResponse = {
    languages: [
      {
        target_language: 'en-GB',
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
        target_language: 'it-IT',
        is_active: false,
        plan: null,
        progress: null,
      },
    ],
    all_supported_languages: ['en-US', 'en-GB', 'es-ES'],
  }

  it('populates userLanguages from API', async () => {
    mockApiFetch.mockResolvedValueOnce(mockResponse(fullResponse))

    await useLanguageStore.getState().fetchLanguages()

    const state = useLanguageStore.getState()
    expect(state.userLanguages).toHaveLength(2)
    expect(state.userLanguages[0].target_language).toBe('en-GB')
    expect(state.userLanguages[1].target_language).toBe('it-IT')
  })

  it('sets activeLanguage to the active language from API', async () => {
    mockApiFetch.mockResolvedValueOnce(mockResponse(fullResponse))

    await useLanguageStore.getState().fetchLanguages()

    const state = useLanguageStore.getState()
    expect(state.activeLanguage).not.toBeNull()
    expect(state.activeLanguage!.code).toBe('en-GB')
    expect(state.activeLanguage!.name).toBe('English (UK)')
  })

  it('sets availableLanguageCodes from API', async () => {
    mockApiFetch.mockResolvedValueOnce(mockResponse(fullResponse))

    await useLanguageStore.getState().fetchLanguages()

    expect(useLanguageStore.getState().availableLanguageCodes).toEqual([
      'en-US',
      'en-GB',
      'es-ES',
    ])
  })

  it('maps plan fields correctly including cefr_level', async () => {
    mockApiFetch.mockResolvedValueOnce(mockResponse(fullResponse))

    await useLanguageStore.getState().fetchLanguages()

    const plan = useLanguageStore.getState().userLanguages[0].plan
    expect(plan).not.toBeNull()
    expect(plan!.cefr_level).toBe('B1')
    expect(plan!.progress_day).toBe(42)
    expect(plan!.total_days).toBe(48)
    expect(plan!.completion_pct).toBe(87.5)
  })

  it('maps progress fields correctly', async () => {
    mockApiFetch.mockResolvedValueOnce(mockResponse(fullResponse))

    await useLanguageStore.getState().fetchLanguages()

    const progress = useLanguageStore.getState().userLanguages[0].progress
    expect(progress).not.toBeNull()
    expect(progress!.total_xp).toBe(12500)
    expect(progress!.current_streak).toBe(23)
    expect(progress!.lessons_completed).toBe(38)
  })

  it('handles null plan and progress for inactive language', async () => {
    mockApiFetch.mockResolvedValueOnce(mockResponse(fullResponse))

    await useLanguageStore.getState().fetchLanguages()

    const lang = useLanguageStore.getState().userLanguages[1]
    expect(lang.plan).toBeNull()
    expect(lang.progress).toBeNull()
  })

  it('keeps activeLanguage null when no language is active', async () => {
    const noActive = {
      languages: [
        {
          target_language: 'es-ES',
          is_active: false,
          plan: null,
          progress: null,
        },
      ],
      all_supported_languages: ['es-ES'],
    }
    mockApiFetch.mockResolvedValueOnce(mockResponse(noActive))

    await useLanguageStore.getState().fetchLanguages()

    expect(useLanguageStore.getState().activeLanguage).toBeNull()
  })

  it('handles empty languages array', async () => {
    const empty = { languages: [], all_supported_languages: ['en-US'] }
    mockApiFetch.mockResolvedValueOnce(mockResponse(empty))

    await useLanguageStore.getState().fetchLanguages()

    expect(useLanguageStore.getState().userLanguages).toEqual([])
    expect(useLanguageStore.getState().activeLanguage).toBeNull()
  })

  it('handles missing all_supported_languages gracefully', async () => {
    const noAllSupported = { languages: [] }
    mockApiFetch.mockResolvedValueOnce(mockResponse(noAllSupported))

    await useLanguageStore.getState().fetchLanguages()

    expect(useLanguageStore.getState().availableLanguageCodes).toEqual([])
  })

  it('keeps state unchanged on API error (non-ok response)', async () => {
    useLanguageStore.setState({
      userLanguages: [
        {
          target_language: 'en-GB',
          is_active: true,
          plan: null,
          progress: null,
        },
      ],
      availableLanguageCodes: ['en-GB'],
    })
    mockApiFetch.mockResolvedValueOnce(mockResponse(null, false, 500))

    await useLanguageStore.getState().fetchLanguages()

    const state = useLanguageStore.getState()
    expect(state.userLanguages).toHaveLength(1)
    expect(state.availableLanguageCodes).toEqual(['en-GB'])
  })

  it('keeps state unchanged on network error', async () => {
    useLanguageStore.setState({
      userLanguages: [
        {
          target_language: 'en-GB',
          is_active: true,
          plan: null,
          progress: null,
        },
      ],
      availableLanguageCodes: ['en-GB'],
    })
    mockApiFetch.mockRejectedValueOnce(new Error('network error'))

    await useLanguageStore.getState().fetchLanguages()

    const state = useLanguageStore.getState()
    expect(state.userLanguages).toHaveLength(1)
  })

  it('keeps an invalidated snapshot invalid until a successful refresh', async () => {
    useLanguageStore.setState({ needsRefresh: true })
    mockApiFetch.mockResolvedValueOnce(mockResponse({}, false, 502))
    expect(await useLanguageStore.getState().fetchLanguages()).toBe(false)
    expect(useLanguageStore.getState().needsRefresh).toBe(true)
    mockApiFetch.mockResolvedValueOnce(mockResponse(fullResponse))
    expect(await useLanguageStore.getState().fetchLanguages()).toBe(true)
    expect(useLanguageStore.getState().needsRefresh).toBe(false)
  })

  it('discards a response started before invalidation even if the new refresh fails', async () => {
    let finishOld: (response: Response) => void = () => {}
    mockApiFetch.mockImplementationOnce(
      () =>
        new Promise((resolve) => {
          finishOld = resolve
        })
    )
    const oldRequest = useLanguageStore.getState().fetchLanguages()
    useLanguageStore.getState().invalidateLanguages()
    mockApiFetch.mockResolvedValueOnce(mockResponse({}, false, 502))
    expect(await useLanguageStore.getState().fetchLanguages()).toBe(false)
    finishOld(mockResponse(fullResponse))
    expect(await oldRequest).toBe(false)
    expect(useLanguageStore.getState().needsRefresh).toBe(true)
    expect(useLanguageStore.getState().activeLanguage).toBeNull()
  })

  it('does not overwrite a newer summary with an older response', async () => {
    let finishOld: (response: Response) => void = () => {}
    mockApiFetch.mockImplementationOnce(
      () =>
        new Promise((resolve) => {
          finishOld = resolve
        })
    )
    const oldRequest = useLanguageStore.getState().fetchLanguages()
    useLanguageStore.getState().invalidateLanguages()
    const updated = {
      ...fullResponse,
      languages: [
        {
          ...fullResponse.languages[0],
          plan: { ...fullResponse.languages[0].plan, id: 8 },
        },
      ],
    }
    mockApiFetch.mockResolvedValueOnce(mockResponse(updated))
    expect(await useLanguageStore.getState().fetchLanguages()).toBe(true)
    finishOld(mockResponse(fullResponse))
    expect(await oldRequest).toBe(false)
    expect(useLanguageStore.getState().userLanguages[0].plan?.id).toBe(8)
    expect(useLanguageStore.getState().needsRefresh).toBe(false)
  })

  it('cancels only the local wait and still publishes the shared language response', async () => {
    const controller = new AbortController()
    useLanguageStore.setState({ needsRefresh: true })
    let finish!: (response: Response) => void
    mockApiFetch.mockReturnValueOnce(
      new Promise((resolve) => {
        finish = resolve
      })
    )
    const page = useLanguageStore.getState().fetchLanguages(controller.signal)
    const selector = useLanguageStore.getState().fetchLanguages()
    controller.abort()
    expect(await page).toBe(false)
    expect(useLanguageStore.getState().needsRefresh).toBe(true)
    expect(useLanguageStore.getState().activeLanguage).toBeNull()
    expect(mockApiFetch).toHaveBeenCalledTimes(1)
    expect(mockApiFetch.mock.calls[0][1]?.signal?.aborted).toBe(false)
    finish(mockResponse(fullResponse))
    expect(await selector).toBe(true)
    expect(useLanguageStore.getState().activeLanguage?.code).toBe('en-GB')
    expect(useLanguageStore.getState().needsRefresh).toBe(false)
  })

  it('does not start a global query for an already cancelled consumer', async () => {
    const controller = new AbortController()
    controller.abort()
    expect(
      await useLanguageStore.getState().fetchLanguages(controller.signal)
    ).toBe(false)
    expect(mockApiFetch).not.toHaveBeenCalled()
  })

  it('does not let an invalidated query clear the newer in-flight query', async () => {
    let finishOld!: (response: Response) => void
    let finishNew!: (response: Response) => void
    mockApiFetch
      .mockReturnValueOnce(
        new Promise((resolve) => {
          finishOld = resolve
        })
      )
      .mockReturnValueOnce(
        new Promise((resolve) => {
          finishNew = resolve
        })
      )
    const old = useLanguageStore.getState().fetchLanguages()
    useLanguageStore.getState().invalidateLanguages()
    const current = useLanguageStore.getState().fetchLanguages()
    finishOld(mockResponse(fullResponse))
    expect(await old).toBe(false)
    const subscriber = useLanguageStore.getState().fetchLanguages()
    expect(mockApiFetch).toHaveBeenCalledTimes(2)
    finishNew(mockResponse(fullResponse))
    expect(await current).toBe(true)
    expect(await subscriber).toBe(true)
  })

  it('clears the previous session immediately, even if the new lookup fails', async () => {
    mockApiFetch.mockResolvedValueOnce(mockResponse(fullResponse))
    const { fetchLanguages, invalidateLanguages } = useLanguageStore.getState()
    expect(await fetchLanguages()).toBe(true)
    invalidateLanguages()
    const snapshot = useLanguageStore.getState()
    expect(snapshot.userLanguages[0].plan?.cefr_level).toBe('B1')

    const previous = Promise.withResolvers<Response>()
    const current = Promise.withResolvers<Response>()
    mockApiFetch
      .mockReturnValueOnce(previous.promise)
      .mockReturnValueOnce(current.promise)
    const old = fetchLanguages()
    useAuthStore.getState().setTokens('rotated')
    expect(useLanguageStore.getState()).toBe(snapshot)
    const sameSession = fetchLanguages()
    expect(mockApiFetch).toHaveBeenCalledTimes(2)

    useAuthStore.getState().logout()
    const empty = {
      activeLanguage: null,
      userLanguages: [],
      availableLanguageCodes: [],
      needsRefresh: false,
      isSwitching: false,
    }
    expect(useLanguageStore.getState()).toMatchObject({
      ...empty,
      invalidationVersion: snapshot.invalidationVersion + 1,
    })
    useAuthStore.getState().startSession('another-session')
    const lookup = fetchLanguages()
    const replacement = useLanguageStore.getState()
    expect(replacement).toMatchObject({
      ...empty,
      invalidationVersion: snapshot.invalidationVersion + 2,
    })
    previous.resolve(mockResponse(fullResponse))
    expect(await old).toBe(false)
    expect(await sameSession).toBe(false)
    const shared = fetchLanguages()
    expect(mockApiFetch).toHaveBeenCalledTimes(3)
    current.resolve(mockResponse(null, false, 503))
    expect(await lookup).toBe(false)
    expect(await shared).toBe(false)
    expect(useLanguageStore.getState()).toBe(replacement)
  })

  it.each([
    ['switchLanguage', 'success'],
    ['switchLanguage', 'server error'],
    ['switchLanguage', 'network error'],
    ['addLanguage', 'success'],
    ['addLanguage', 'server error'],
    ['addLanguage', 'network error'],
    ['removeLanguage', 'success'],
    ['removeLanguage', 'server error'],
    ['removeLanguage', 'network error'],
  ] as const)(
    'ignores a previous session’s %s (%s) during the new session’s switch',
    async (operation, outcome) => {
      const previous = Promise.withResolvers<Response>()
      const current = Promise.withResolvers<Response>()
      mockApiFetch
        .mockReturnValueOnce(previous.promise)
        .mockReturnValueOnce(current.promise)
      const old = useLanguageStore.getState()[operation]('es-ES')
      useAuthStore.getState().startSession('replacement')
      const switching = useLanguageStore.getState().switchLanguage('it-IT')
      const replacement = useLanguageStore.getState()
      expect(replacement.isSwitching).toBe(true)

      if (outcome === 'network error') previous.reject(new Error('offline'))
      else if (outcome === 'server error')
        previous.resolve(mockResponse(null, false, 502))
      else previous.resolve(mockResponse({}))
      expect(await old).toBe(false)
      expect(useLanguageStore.getState()).toBe(replacement)
      expect(mockApiFetch).toHaveBeenCalledTimes(2)

      current.resolve(mockResponse(null, false, 422))
      expect(await switching).toBe(false)
      expect(useLanguageStore.getState().isSwitching).toBe(false)
    }
  )

  it.each(['add', 'remove'])(
    'does not reuse a pre-mutation query after %s',
    async (operation) => {
      let finishOld!: (response: Response) => void
      mockApiFetch.mockReturnValueOnce(
        new Promise((resolve) => {
          finishOld = resolve
        })
      )
      const old = useLanguageStore.getState().fetchLanguages()
      mockApiFetch
        .mockResolvedValueOnce(mockResponse({}))
        .mockResolvedValueOnce(mockResponse(fullResponse))
      const ok =
        operation === 'add'
          ? await useLanguageStore.getState().addLanguage('de-DE')
          : await useLanguageStore.getState().removeLanguage('it-IT')
      expect(ok).toBe(true)
      expect(mockApiFetch).toHaveBeenCalledTimes(3)
      finishOld(mockResponse({ languages: [] }))
      expect(await old).toBe(false)
      expect(useLanguageStore.getState().activeLanguage?.code).toBe('en-GB')
    }
  )
})

describe('useLanguageStore — switchLanguage', () => {
  beforeEach(() => {
    useLanguageStore.setState({
      activeLanguage: null,
      userLanguages: [],
      supportedLanguages: SUPPORTED_TARGET_LANGUAGES,
      availableLanguageCodes: ['en-US', 'en-GB', 'es-ES'],
      isSwitching: false,
      needsRefresh: false,
    })
    vi.clearAllMocks()
  })

  it('sets isSwitching to true while switching and resets on success', async () => {
    mockApiFetch.mockResolvedValueOnce(
      mockResponse({ target_language: 'es-ES', is_active: true })
    )
    mockApiFetch.mockResolvedValueOnce(
      mockResponse({
        languages: [
          {
            target_language: 'es-ES',
            is_active: true,
            plan: null,
            progress: null,
          },
        ],
        all_supported_languages: ['es-ES'],
      })
    )

    const promise = useLanguageStore.getState().switchLanguage('es-ES')

    expect(useLanguageStore.getState().isSwitching).toBe(true)

    const result = await promise

    expect(result).toBe(true)
    expect(useLanguageStore.getState().isSwitching).toBe(false)
  })

  it('rejects overlapping switches throughout PUT and reconciliation without releasing the lock', async () => {
    let finishPut!: (response: Response) => void
    let finishGet!: (response: Response) => void
    mockApiFetch
      .mockReturnValueOnce(
        new Promise((resolve) => {
          finishPut = resolve
        })
      )
      .mockReturnValueOnce(
        new Promise((resolve) => {
          finishGet = resolve
        })
      )
    const first = useLanguageStore.getState().switchLanguage('de-DE')
    expect(await useLanguageStore.getState().switchLanguage('fr-FR')).toBe(
      false
    )
    expect(mockApiFetch).toHaveBeenCalledTimes(1)
    expect(useLanguageStore.getState().isSwitching).toBe(true)
    finishPut(mockResponse({}))
    await vi.waitFor(() => expect(mockApiFetch).toHaveBeenCalledTimes(2))
    expect(await useLanguageStore.getState().switchLanguage('fr-FR')).toBe(
      false
    )
    expect(useLanguageStore.getState().isSwitching).toBe(true)
    expect(mockApiFetch).toHaveBeenCalledTimes(2)
    finishGet(
      mockResponse({
        languages: [{ target_language: 'de-DE', is_active: true }],
      })
    )
    expect(await first).toBe(true)
    expect(useLanguageStore.getState().isSwitching).toBe(false)
    expect(useLanguageStore.getState().activeLanguage?.code).toBe('de-DE')
  })

  it('resets isSwitching even on API failure', async () => {
    mockApiFetch.mockRejectedValueOnce(new Error('network error'))

    const result = await useLanguageStore.getState().switchLanguage('es-ES')

    expect(result).toBe(false)
    expect(useLanguageStore.getState().isSwitching).toBe(false)
    expect(useLanguageStore.getState().needsRefresh).toBe(true)
  })

  it('resets isSwitching on non-ok response', async () => {
    mockApiFetch.mockResolvedValueOnce(mockResponse(null, false, 400))

    const result = await useLanguageStore.getState().switchLanguage('es-ES')

    expect(result).toBe(false)
    expect(useLanguageStore.getState().isSwitching).toBe(false)
  })

  it('calls PUT with correct body', async () => {
    mockApiFetch.mockResolvedValueOnce(mockResponse({}))
    mockApiFetch.mockResolvedValueOnce(
      mockResponse({ languages: [], all_supported_languages: [] })
    )

    await useLanguageStore.getState().switchLanguage('it-IT')

    expect(mockApiFetch).toHaveBeenCalledWith('/api/languages/active', {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ target_language: 'it-IT' }),
      signal: expect.any(AbortSignal),
    })
  })

  it('calls fetchLanguages after successful switch', async () => {
    mockApiFetch.mockResolvedValueOnce(mockResponse({}))
    mockApiFetch.mockResolvedValueOnce(
      mockResponse({ languages: [], all_supported_languages: [] })
    )

    await useLanguageStore.getState().switchLanguage('en-US')

    expect(mockApiFetch).toHaveBeenCalledTimes(2)
    expect(mockApiFetch).toHaveBeenNthCalledWith(2, '/api/languages', {
      signal: expect.any(AbortSignal),
    })
  })

  it('does not call fetchLanguages when PUT fails', async () => {
    mockApiFetch.mockResolvedValueOnce(mockResponse(null, false, 400))

    await useLanguageStore.getState().switchLanguage('en-US')

    expect(mockApiFetch).toHaveBeenCalledTimes(1)
    expect(useLanguageStore.getState().needsRefresh).toBe(false)
  })

  it.each([408, 500, 502])(
    'invalidates an uncertain HTTP %s switch result without repeating PUT',
    async (status) => {
      mockApiFetch.mockResolvedValueOnce(mockResponse(null, false, status))
      expect(await useLanguageStore.getState().switchLanguage('es-ES')).toBe(
        false
      )
      expect(useLanguageStore.getState().needsRefresh).toBe(true)
      expect(useLanguageStore.getState().isSwitching).toBe(false)
      expect(mockApiFetch).toHaveBeenCalledTimes(1)
    }
  )

  it('reports a failed refresh after a persisted switch and recovers without another PUT', async () => {
    mockApiFetch
      .mockResolvedValueOnce(mockResponse({}))
      .mockResolvedValueOnce(mockResponse({}, false, 502))
    expect(await useLanguageStore.getState().switchLanguage('es-ES')).toBe(
      false
    )
    expect(useLanguageStore.getState().needsRefresh).toBe(true)
    expect(useLanguageStore.getState().isSwitching).toBe(false)
    mockApiFetch.mockResolvedValueOnce(
      mockResponse({
        languages: [
          {
            target_language: 'es-ES',
            is_active: true,
            plan: null,
            progress: null,
          },
        ],
      })
    )
    expect(await useLanguageStore.getState().fetchLanguages()).toBe(true)
    expect(useLanguageStore.getState().activeLanguage?.code).toBe('es-ES')
    expect(useLanguageStore.getState().needsRefresh).toBe(false)
    expect(
      mockApiFetch.mock.calls.filter(([, options]) => options?.method === 'PUT')
    ).toHaveLength(1)
  })
})

describe('useLanguageStore — addLanguage', () => {
  beforeEach(() => {
    useLanguageStore.setState({
      activeLanguage: null,
      userLanguages: [],
      supportedLanguages: SUPPORTED_TARGET_LANGUAGES,
      availableLanguageCodes: [],
      isSwitching: false,
      needsRefresh: false,
    })
    vi.clearAllMocks()
  })

  it('calls POST with correct body and then fetchLanguages', async () => {
    mockApiFetch.mockResolvedValueOnce(mockResponse({}))
    mockApiFetch.mockResolvedValueOnce(
      mockResponse({ languages: [], all_supported_languages: [] })
    )

    await useLanguageStore.getState().addLanguage('es-ES')

    expect(mockApiFetch).toHaveBeenCalledWith('/api/languages', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ target_language: 'es-ES' }),
      signal: expect.any(AbortSignal),
    })
    expect(mockApiFetch).toHaveBeenCalledTimes(2)
  })

  it('keeps Portuguese variants separate through add, switch, and remove', async () => {
    const response = (active: string, codes = ['pt-BR', 'pt-PT']) => ({
      languages: codes.map((code) => ({
        target_language: code,
        is_active: code === active,
        plan: null,
        progress: null,
      })),
      all_supported_languages: ['pt-BR', 'pt-PT'],
    })
    mockApiFetch
      .mockResolvedValueOnce(mockResponse({}))
      .mockResolvedValueOnce(mockResponse(response('pt-BR')))
    expect(await useLanguageStore.getState().addLanguage('pt-BR')).toBe(true)
    expect(useLanguageStore.getState().activeLanguage?.code).toBe('pt-BR')
    expect(useLanguageStore.getState().availableLanguageCodes).toEqual([
      'pt-BR',
      'pt-PT',
    ])

    mockApiFetch
      .mockResolvedValueOnce(mockResponse({}))
      .mockResolvedValueOnce(mockResponse(response('pt-PT')))
    expect(await useLanguageStore.getState().switchLanguage('pt-PT')).toBe(true)
    expect(useLanguageStore.getState().activeLanguage?.flagPath).toBe(
      '/flags/portugal.jpg'
    )

    mockApiFetch
      .mockResolvedValueOnce(mockResponse(null, true, 204))
      .mockResolvedValueOnce(mockResponse(response('pt-PT', ['pt-PT'])))
    expect(await useLanguageStore.getState().removeLanguage('pt-BR')).toBe(true)
    expect(mockApiFetch).toHaveBeenCalledWith('/api/languages/pt-BR', {
      method: 'DELETE',
      signal: expect.any(AbortSignal),
    })
    expect(
      useLanguageStore
        .getState()
        .userLanguages.map((lang) => lang.target_language)
    ).toEqual(['pt-PT'])
    expect(useLanguageStore.getState().activeLanguage?.code).toBe('pt-PT')
  })

  it.each([
    ['nl-NL', '/flags/netherlands.jpg'],
    ['ru-RU', '/flags/russia.jpg'],
    ['sv-SE', '/flags/sweden.jpg'],
    ['da-DK', '/flags/denmark.jpg'],
    ['cs-CZ', '/flags/czech_republic.jpg'],
    ['hr-HR', '/flags/croatia.jpg'],
    ['fi-FI', '/flags/finland.jpg'],
    ['ro-RO', '/flags/romania.jpg'],
    ['el-GR', '/flags/greece.jpg'],
    ['sk-SK', '/flags/slovakia.jpg'],
    ['sl-SI', '/flags/slovenia.jpg'],
    ['bg-BG', '/flags/bulgaria.jpg'],
    ['et-EE', '/flags/estonia.jpg'],
  ])(
    'adds, switches, and removes %s while retaining English',
    async (code, flagPath) => {
      const response = (active: string, codes = ['en-GB', code]) => ({
        languages: codes.map((code) => ({
          target_language: code,
          is_active: code === active,
          plan: null,
          progress: null,
        })),
        all_supported_languages: ['en-GB', code],
      })
      mockApiFetch
        .mockResolvedValueOnce(mockResponse({}))
        .mockResolvedValueOnce(mockResponse(response(code)))
      expect(await useLanguageStore.getState().addLanguage(code)).toBe(true)
      expect(mockApiFetch).toHaveBeenCalledWith('/api/languages', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ target_language: code }),
        signal: expect.any(AbortSignal),
      })
      expect(useLanguageStore.getState().activeLanguage?.flagPath).toBe(
        flagPath
      )
      expect(useLanguageStore.getState().activeLanguage?.code).toBe(code)
      expect(useLanguageStore.getState().availableLanguageCodes).toContain(code)

      mockApiFetch
        .mockResolvedValueOnce(mockResponse({}))
        .mockResolvedValueOnce(mockResponse(response('en-GB')))
      expect(await useLanguageStore.getState().switchLanguage('en-GB')).toBe(
        true
      )
      expect(useLanguageStore.getState().activeLanguage?.code).toBe('en-GB')

      mockApiFetch
        .mockResolvedValueOnce(mockResponse({}))
        .mockResolvedValueOnce(mockResponse(response(code)))
      expect(await useLanguageStore.getState().switchLanguage(code)).toBe(true)
      expect(mockApiFetch).toHaveBeenCalledWith('/api/languages/active', {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ target_language: code }),
        signal: expect.any(AbortSignal),
      })
      expect(useLanguageStore.getState().activeLanguage?.code).toBe(code)

      mockApiFetch
        .mockResolvedValueOnce(mockResponse({}))
        .mockResolvedValueOnce(mockResponse(response('en-GB')))
      expect(await useLanguageStore.getState().switchLanguage('en-GB')).toBe(
        true
      )

      mockApiFetch
        .mockResolvedValueOnce(mockResponse(null, true, 204))
        .mockResolvedValueOnce(mockResponse(response('en-GB', ['en-GB'])))
      expect(await useLanguageStore.getState().removeLanguage(code)).toBe(true)
      expect(mockApiFetch).toHaveBeenCalledWith(`/api/languages/${code}`, {
        method: 'DELETE',
        signal: expect.any(AbortSignal),
      })
      expect(
        useLanguageStore
          .getState()
          .userLanguages.map((lang) => lang.target_language)
      ).toEqual(['en-GB'])
      expect(useLanguageStore.getState().activeLanguage?.code).toBe('en-GB')
    }
  )

  it('does not call fetchLanguages when POST fails', async () => {
    mockApiFetch.mockResolvedValueOnce(mockResponse(null, false, 409))

    expect(await useLanguageStore.getState().addLanguage('es-ES')).toBe(false)
    expect(useLanguageStore.getState().needsRefresh).toBe(false)
    expect(mockApiFetch).toHaveBeenCalledTimes(1)
  })

  it('bounds the POST and reads the active language after its deadline', async () => {
    const controller = new AbortController()
    const timeout = vi.spyOn(AbortSignal, 'timeout')
    try {
      timeout.mockReturnValueOnce(controller.signal)
      const pending = Promise.withResolvers<Response>()
      mockApiFetch.mockReturnValueOnce(pending.promise).mockResolvedValueOnce(
        mockResponse({
          languages: [{ target_language: 'en-GB', is_active: true }],
        })
      )
      const adding = useLanguageStore.getState().addLanguage('es-ES')
      expect(timeout).toHaveBeenCalledWith(20_000)
      expect(mockApiFetch.mock.calls[0][1]?.signal).toBe(controller.signal)
      controller.abort()
      pending.reject(controller.signal.reason)
      expect(await adding).toBe(false)
      expect(useLanguageStore.getState().activeLanguage?.code).toBe('en-GB')
      expect(useLanguageStore.getState().needsRefresh).toBe(false)
      expect(mockApiFetch).toHaveBeenCalledTimes(2)
    } finally {
      timeout.mockRestore()
    }
  })

  it.each([true, false])(
    'retains a failed reconciliation until GET succeeds (POST confirmed: %s)',
    async (confirmed) => {
      const { addLanguage } = useLanguageStore.getState()
      if (confirmed) mockApiFetch.mockResolvedValueOnce(mockResponse({}))
      else mockApiFetch.mockRejectedValueOnce(new TypeError('network error'))
      mockApiFetch.mockResolvedValueOnce(mockResponse({}, false, 503))
      expect(await addLanguage('pt-PT')).toBe(confirmed)
      expect(useLanguageStore.getState().needsRefresh).toBe(true)
      expect(await addLanguage('pt-PT')).toBe(false)
      expect(
        mockApiFetch.mock.calls.map(([, options]) => options?.method ?? 'GET')
      ).toEqual(['POST', 'GET'])
    }
  )

  it.each([408, 503])(
    'recognizes the active addition after HTTP %s using only GET',
    async (status) => {
      const pending = Promise.withResolvers<Response>()
      mockApiFetch.mockReturnValueOnce(pending.promise).mockResolvedValueOnce(
        mockResponse({
          languages: [{ target_language: 'es-ES', is_active: true }],
        })
      )
      const { addLanguage } = useLanguageStore.getState()
      const adding = addLanguage('es-ES')
      expect(await addLanguage('es-ES')).toBe(false)
      pending.resolve(mockResponse(null, false, status))
      expect(await adding).toBe(true)
      expect(
        mockApiFetch.mock.calls.map(([, options]) => options?.method ?? 'GET')
      ).toEqual(['POST', 'GET'])
    }
  )
})

describe('useLanguageStore — removeLanguage', () => {
  beforeEach(() => {
    useLanguageStore.setState({
      activeLanguage: null,
      userLanguages: [
        {
          target_language: 'es-ES',
          is_active: true,
          plan: null,
          progress: null,
        },
        {
          target_language: 'it-IT',
          is_active: false,
          plan: null,
          progress: null,
        },
      ],
      supportedLanguages: SUPPORTED_TARGET_LANGUAGES,
      availableLanguageCodes: ['es-ES', 'it-IT'],
      isSwitching: false,
      needsRefresh: false,
    })
    vi.clearAllMocks()
  })

  it('calls DELETE with URL-encoded code and then fetchLanguages', async () => {
    mockApiFetch.mockResolvedValueOnce(mockResponse(null, true, 204))
    mockApiFetch.mockResolvedValueOnce(
      mockResponse({ languages: [], all_supported_languages: [] })
    )

    await useLanguageStore.getState().removeLanguage('it-IT')

    expect(mockApiFetch).toHaveBeenCalledWith('/api/languages/it-IT', {
      method: 'DELETE',
      signal: expect.any(AbortSignal),
    })
    expect(mockApiFetch).toHaveBeenCalledTimes(2)
  })

  it('encodes codes with special chars', async () => {
    mockApiFetch.mockResolvedValueOnce(mockResponse(null, true, 204))
    mockApiFetch.mockResolvedValueOnce(
      mockResponse({ languages: [], all_supported_languages: [] })
    )

    await useLanguageStore.getState().removeLanguage('pt-PT')

    expect(mockApiFetch).toHaveBeenCalledWith('/api/languages/pt-PT', {
      method: 'DELETE',
      signal: expect.any(AbortSignal),
    })
  })

  it('preserves the catalog when the server rejects the deletion', async () => {
    mockApiFetch.mockResolvedValueOnce(mockResponse(null, false, 400))

    const snapshot = useLanguageStore.getState()
    expect(await snapshot.removeLanguage('es-ES')).toBe(false)

    expect(useLanguageStore.getState()).toBe(snapshot)
    expect(mockApiFetch).toHaveBeenCalledTimes(1)
  })

  it.each([408, 503])(
    'reconciles an HTTP %s using GET and reports the language still present',
    async (status) => {
      const { removeLanguage, userLanguages } = useLanguageStore.getState()
      mockApiFetch
        .mockResolvedValueOnce(mockResponse(null, false, status))
        .mockResolvedValueOnce(mockResponse({ languages: userLanguages }))

      expect(await removeLanguage('it-IT')).toBe(false)
      expect(mockApiFetch).toHaveBeenCalledTimes(2)
      expect(mockApiFetch).toHaveBeenNthCalledWith(2, '/api/languages', {
        signal: expect.any(AbortSignal),
      })
      expect(useLanguageStore.getState().needsRefresh).toBe(false)
    }
  )

  it('uses a fresh GET after the DELETE deadline and recognizes a committed deletion', async () => {
    const controller = new AbortController()
    const timeout = vi.spyOn(AbortSignal, 'timeout')
    try {
      timeout.mockReturnValueOnce(controller.signal)
      const pending = Promise.withResolvers<Response>()
      mockApiFetch
        .mockReturnValueOnce(pending.promise)
        .mockResolvedValueOnce(mockResponse({ languages: [] }))
      const result = useLanguageStore.getState().removeLanguage('it-IT')
      expect(timeout).toHaveBeenCalledWith(20_000)
      expect(mockApiFetch).toHaveBeenNthCalledWith(1, '/api/languages/it-IT', {
        method: 'DELETE',
        signal: controller.signal,
      })
      controller.abort(new DOMException('Deadline exceeded', 'TimeoutError'))
      pending.resolve(mockResponse(null, false, 400))
      expect(await result).toBe(true)
      expect(mockApiFetch).toHaveBeenCalledTimes(2)
      expect(mockApiFetch).toHaveBeenNthCalledWith(2, '/api/languages', {
        signal: expect.any(AbortSignal),
      })
      expect(useLanguageStore.getState().needsRefresh).toBe(false)
    } finally {
      timeout.mockRestore()
    }
  })

  it.each([true, false])(
    'blocks another DELETE until GET recovers (DELETE confirmed: %s)',
    async (confirmed) => {
      const { removeLanguage, fetchLanguages, userLanguages } =
        useLanguageStore.getState()
      if (confirmed) {
        mockApiFetch.mockResolvedValueOnce(mockResponse(null, true, 204))
      } else {
        mockApiFetch.mockRejectedValueOnce(new TypeError('network error'))
      }
      mockApiFetch.mockResolvedValueOnce(mockResponse({}, false, 502))
      expect(await removeLanguage('it-IT')).toBe(confirmed)
      expect(useLanguageStore.getState().needsRefresh).toBe(true)
      expect(useLanguageStore.getState().userLanguages).toBe(userLanguages)
      expect(await removeLanguage('it-IT')).toBe(false)
      expect(mockApiFetch).toHaveBeenCalledTimes(2)

      mockApiFetch.mockResolvedValueOnce(mockResponse({ languages: [] }))
      expect(await fetchLanguages()).toBe(true)
      expect(useLanguageStore.getState().needsRefresh).toBe(false)
      expect(
        mockApiFetch.mock.calls.map(([, options]) => options?.method ?? 'GET')
      ).toEqual(['DELETE', 'GET', 'GET'])
    }
  )

  it('does not treat a missing language list as confirmation of deletion', async () => {
    mockApiFetch
      .mockRejectedValueOnce(new TypeError('network error'))
      .mockResolvedValueOnce(mockResponse({}))
    const { removeLanguage, userLanguages } = useLanguageStore.getState()
    expect(await removeLanguage('it-IT')).toBe(false)
    expect(useLanguageStore.getState().userLanguages).toBe(userLanguages)
    expect(useLanguageStore.getState().needsRefresh).toBe(true)
  })

  it('discards a confirmed deletion if the session changes during reconciliation', async () => {
    const pending = Promise.withResolvers<Response>()
    mockApiFetch
      .mockResolvedValueOnce(mockResponse(null, true, 204))
      .mockReturnValueOnce(pending.promise)
    const result = useLanguageStore.getState().removeLanguage('it-IT')
    await vi.waitFor(() => expect(mockApiFetch).toHaveBeenCalledTimes(2))
    useAuthStore.getState().startSession('replacement')
    const replacement = useLanguageStore.getState()
    pending.resolve(mockResponse({ languages: [] }))
    expect(await result).toBe(false)
    expect(useLanguageStore.getState()).toBe(replacement)
  })
})
