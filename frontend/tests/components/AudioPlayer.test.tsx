import { describe, it, expect, vi, beforeEach, afterEach } from 'vitest'
import { render, screen, fireEvent, waitFor, act } from '@testing-library/react'
import React from 'react'
import { AudioPlayer } from '@/components/ui/AudioPlayer'
import { useAuthStore } from '@/store/auth'
import { useConfigStore } from '@/store/config'

vi.mock('next-intl', () => ({
  useTranslations: () => (key: string) => key,
}))

function makeOkResponse(blob?: Blob) {
  return {
    ok: true,
    status: 200,
    blob: () =>
      Promise.resolve(blob ?? new Blob(['audio'], { type: 'audio/mpeg' })),
    headers: new Headers(),
  }
}

const PLAY = '▶'
const PAUSE = '■'
const ERROR = '↻'
const LOADING = '◌'

// Stores the latest mock Audio instance so tests can inspect it
let currentAudioMock: ReturnType<typeof makeAudioMock> | null = null

function makeAudioMock() {
  return {
    play: vi.fn().mockResolvedValue(undefined),
    pause: vi.fn(),
    onended: null as (() => void) | null,
    onerror: null as (() => void) | null,
    addEventListener: vi.fn(),
    removeEventListener: vi.fn(),
  }
}

describe('AudioPlayer', () => {
  let fetchMock: ReturnType<typeof vi.fn>
  let localStorageStore: Record<string, string>
  let revokeCalls: string[]
  let urlCounter: number

  beforeEach(() => {
    useConfigStore.setState(
      { ...useConfigStore.getInitialState(), loaded: true },
      true
    )
    urlCounter = 0
    revokeCalls = []
    currentAudioMock = makeAudioMock()

    // Replace Audio constructor directly on globalThis (not via stubGlobal)
    // A plain function assignment survives vi.restoreAllMocks()
    ;(globalThis as any).Audio = function () {
      currentAudioMock = makeAudioMock()
      return currentAudioMock
    }

    // Replace fetch directly
    fetchMock = vi.fn()
    ;(globalThis as any).fetch = fetchMock

    // Spy on URL static methods — these get restored by setup.ts afterEach,
    // but we re-create them in every beforeEach so it's fine.
    vi.spyOn(URL, 'createObjectURL').mockImplementation(() => {
      urlCounter++
      return `blob:fake-url-${urlCounter}`
    })
    vi.spyOn(URL, 'revokeObjectURL').mockImplementation((url: string) => {
      revokeCalls.push(url)
    })

    // Fresh localStorage
    localStorageStore = {}
    ;(globalThis as any).localStorage = {
      getItem: vi.fn((key: string) => localStorageStore[key] ?? null),
      setItem: vi.fn((key: string, value: string) => {
        localStorageStore[key] = value
      }),
      removeItem: vi.fn((key: string) => {
        delete localStorageStore[key]
      }),
      clear: vi.fn(() => {
        localStorageStore = {}
      }),
      get length() {
        return Object.keys(localStorageStore).length
      },
      key: vi.fn((i: number) => Object.keys(localStorageStore)[i] ?? null),
    }

    useAuthStore.setState({ accessToken: null, user: null })
  })

  afterEach(() => {
    // beforeEach overwrites all globals, so no manual cleanup needed here.
    // vi.restoreAllMocks() (called in setup.ts) already handles spies and vi.fn mocks.
  })

  // ───────────── RENDERING ─────────────

  it('renders in idle state with the play symbol', () => {
    render(<AudioPlayer text="Hello" />)
    expect(screen.getByText(PLAY)).toBeDefined()
  })

  it('renders idle aria-label', () => {
    render(<AudioPlayer text="Hello" />)
    expect(screen.getByLabelText('ariaListen')).toBeDefined()
  })

  it('renders idle title', () => {
    render(<AudioPlayer text="Hello" />)
    expect(screen.getByTitle('listen')).toBeDefined()
  })

  it('applies sm size class by default', () => {
    render(<AudioPlayer text="Hello" />)
    expect(screen.getByRole('button')).toHaveClass(
      'fl-btn-icon',
      'fl-btn-compact'
    )
  })

  it('applies md size class when size=md', () => {
    render(<AudioPlayer text="Hello" size="md" />)
    expect(screen.getByRole('button')).not.toHaveClass('fl-btn-compact')
  })

  it('applies custom className', () => {
    render(<AudioPlayer text="Hello" className="custom-audio" />)
    expect(screen.getByRole('button').className).toContain('custom-audio')
  })

  it('has idle-only color classes (no active/animation/error)', () => {
    render(<AudioPlayer text="Hello" />)
    const c = screen.getByRole('button').className.split(/\s+/).filter(Boolean)
    expect(c).toContain('text-fl-muted-1')
    expect(c).not.toContain('text-fl-fg')
    expect(c).not.toContain('animate-pulse')
    expect(c).not.toContain('text-fl-error-fg')
  })

  // ───────────── PLAY FLOW ─────────────

  it.each([undefined, '/api/phrasebook/audio/greetings/0?language=es'])(
    'recovers expired authentication for %s without changing the audio request',
    async (audioUrl) => {
      useAuthStore.getState().startSession('expired')
      const requests: RequestInit[] = []
      fetchMock.mockImplementation(
        async (url: string, options: RequestInit) => {
          if (url === '/api/auth/refresh')
            return new Response(JSON.stringify({ access_token: 'renewed' }))
          requests.push({ ...options, headers: { ...options.headers } })
          return requests.length === 1
            ? new Response(null, { status: 401 })
            : makeOkResponse()
        }
      )
      render(<AudioPlayer text="Hello" audioUrl={audioUrl} studyPlanId={42} />)
      await act(async () => fireEvent.click(screen.getByRole('button')))
      expect(screen.getByText(PAUSE)).toBeDefined()
      expect(
        fetchMock.mock.calls.filter(([url]) => url === '/api/auth/refresh')
      ).toHaveLength(1)
      expect(requests).toHaveLength(2)
      expect(new Headers(requests[0].headers).get('Authorization')).toBe(
        'Bearer expired'
      )
      expect(new Headers(requests[1].headers).get('Authorization')).toBe(
        'Bearer renewed'
      )
      expect(requests[1].body).toBe(requests[0].body)
      expect(requests[1].method).toBe(requests[0].method)
      expect(requests[1].signal).toBe(requests[0].signal)
      if (!audioUrl)
        expect(JSON.parse(String(requests[1].body))).toMatchObject({
          text: 'Hello',
          study_plan_id: 42,
        })
      expect(currentAudioMock!.play).toHaveBeenCalledTimes(1)
    }
  )

  it('cancels one audio consumer during shared renewal without canceling its sibling', async () => {
    useAuthStore.getState().startSession('expired')
    let renew!: (response: Response) => void
    const renewal = new Promise<Response>((resolve) => {
      renew = resolve
    })
    const texts: string[] = []
    fetchMock.mockImplementation(async (url: string, options: RequestInit) => {
      if (url === '/api/auth/refresh') return renewal
      texts.push(JSON.parse(String(options.body)).text)
      return new Headers(options.headers).get('Authorization') ===
        'Bearer expired'
        ? new Response(null, { status: 401 })
        : makeOkResponse()
    })
    const view = render(
      <>
        <AudioPlayer text="First" />
        <AudioPlayer text="Second" />
      </>
    )
    await act(async () => {
      screen.getAllByRole('button').forEach((button) => fireEvent.click(button))
    })
    expect(
      fetchMock.mock.calls.filter(([url]) => url === '/api/auth/refresh')
    ).toHaveLength(1)
    view.rerender(
      <>
        <AudioPlayer text="Changed" />
        <AudioPlayer text="Second" />
      </>
    )
    await act(async () =>
      renew(new Response(JSON.stringify({ access_token: 'renewed' })))
    )
    expect(texts).toEqual(['First', 'Second', 'Second'])
    expect(screen.getAllByRole('button')[0]).toHaveTextContent(PLAY)
    expect(screen.getAllByRole('button')[1]).toHaveTextContent(PAUSE)
  })

  it('keeps the audio timeout active while waiting for token renewal', async () => {
    vi.useFakeTimers()
    try {
      useAuthStore.getState().startSession('expired')
      let renew!: (response: Response) => void
      const renewal = new Promise<Response>((resolve) => {
        renew = resolve
      })
      fetchMock
        .mockResolvedValueOnce(new Response(null, { status: 401 }))
        .mockReturnValueOnce(renewal)
      render(<AudioPlayer text="Hello" timeoutMs={100} />)
      await act(async () => fireEvent.click(screen.getByRole('button')))
      await act(async () => vi.advanceTimersByTimeAsync(100))
      expect(screen.getByText(ERROR)).toBeDefined()
      await act(async () =>
        renew(new Response(JSON.stringify({ access_token: 'renewed' })))
      )
      expect(fetchMock).toHaveBeenCalledTimes(2)
      expect(currentAudioMock!.play).not.toHaveBeenCalled()
      expect(useAuthStore.getState().accessToken).toBe('renewed')
    } finally {
      vi.useRealTimers()
    }
  })

  it('discards audio delivered after the account session changes', async () => {
    useAuthStore.getState().startSession('first-account')
    let deliver!: (response: ReturnType<typeof makeOkResponse>) => void
    fetchMock.mockReturnValueOnce(
      new Promise((resolve) => {
        deliver = resolve
      })
    )
    render(<AudioPlayer text="Hello" />)
    fireEvent.click(screen.getByRole('button'))
    act(() => useAuthStore.getState().startSession('second-account'))
    await act(async () => deliver(makeOkResponse()))
    expect(currentAudioMock!.play).not.toHaveBeenCalled()
    expect(screen.getByText(PLAY)).toBeDefined()
  })

  it('calls POST /api/tts with correct body and headers on click', async () => {
    fetchMock.mockResolvedValueOnce(makeOkResponse())

    render(<AudioPlayer text="Hello world" />)

    await act(async () => {
      fireEvent.click(screen.getByRole('button'))
    })

    expect(fetchMock).toHaveBeenCalledWith(
      '/api/tts',
      expect.objectContaining({
        method: 'POST',
        headers: expect.objectContaining({
          'Content-Type': 'application/json',
        }),
        body: JSON.stringify({ text: 'Hello world', voice: undefined }),
      })
    )
  })

  it('keeps custom audio URLs as GET requests by default', async () => {
    fetchMock.mockResolvedValueOnce(makeOkResponse())
    const audioUrl = '/api/phrasebook/audio/greetings/0?language=es'
    render(<AudioPlayer text="Hola" audioUrl={audioUrl} />)

    await act(async () => {
      fireEvent.click(screen.getByRole('button'))
    })

    expect(fetchMock).toHaveBeenCalledWith(
      audioUrl,
      expect.objectContaining({ credentials: 'include', cache: 'no-store' })
    )
    expect(fetchMock.mock.calls[0][1].method).toBeUndefined()
    expect(fetchMock.mock.calls[0][1].body).toBeUndefined()
    expect(screen.getByText(PAUSE)).toBeDefined()
  })

  it.each([
    [{ studyPlanId: 42 }, { study_plan_id: 42 }],
    [{ conversationId: 17 }, { conversation_id: 17 }],
  ])('sends persisted speech context %j', async (props, context) => {
    fetchMock.mockResolvedValueOnce(makeOkResponse())
    render(<AudioPlayer text="Hello" {...props} />)

    await act(async () => {
      fireEvent.click(screen.getByRole('button'))
    })

    expect(JSON.parse(fetchMock.mock.calls[0][1].body)).toEqual({
      text: 'Hello',
      ...context,
    })
  })

  it('cancels pending audio when its plan context changes', async () => {
    let resolveOld!: (response: ReturnType<typeof makeOkResponse>) => void
    fetchMock.mockImplementationOnce(
      () =>
        new Promise((resolve) => {
          resolveOld = resolve
        })
    )
    const { rerender } = render(<AudioPlayer text="Hello" studyPlanId={1} />)
    await act(async () => {
      fireEvent.click(screen.getByRole('button'))
    })
    const signal = fetchMock.mock.calls[0][1].signal as AbortSignal

    rerender(<AudioPlayer text="Hello" studyPlanId={2} />)
    expect(signal.aborted).toBe(true)
    await act(async () => {
      resolveOld(makeOkResponse())
    })
    expect(currentAudioMock!.play).not.toHaveBeenCalled()

    fetchMock.mockResolvedValueOnce(makeOkResponse())
    await act(async () => {
      fireEvent.click(screen.getByRole('button'))
    })
    expect(JSON.parse(fetchMock.mock.calls[1][1].body).study_plan_id).toBe(2)
    expect(screen.getByText(PAUSE)).toBeDefined()
  })

  it('sends X-TTS-Trace-ID header', async () => {
    fetchMock.mockResolvedValueOnce(makeOkResponse())

    render(<AudioPlayer text="Hello" />)
    fireEvent.click(screen.getByRole('button'))

    await waitFor(() => {
      expect(fetchMock.mock.calls[0][1].headers['X-TTS-Trace-ID']).toMatch(
        /^tts-/
      )
    })
  })

  it('sends Authorization header when access token is available', async () => {
    useAuthStore.setState({ accessToken: 'tok-abc123' })
    fetchMock.mockResolvedValueOnce(makeOkResponse())

    render(<AudioPlayer text="Hello" />)
    fireEvent.click(screen.getByRole('button'))

    await waitFor(() => {
      expect(fetchMock.mock.calls[0][1].headers.Authorization).toBe(
        'Bearer tok-abc123'
      )
    })
  })

  it('does not send Authorization header when no access token', async () => {
    fetchMock.mockResolvedValueOnce(makeOkResponse())

    render(<AudioPlayer text="Hello" />)
    fireEvent.click(screen.getByRole('button'))

    await waitFor(() => {
      expect(fetchMock.mock.calls[0][1].headers.Authorization).toBeUndefined()
    })
  })

  it('creates Audio, calls play, transitions to playing', async () => {
    fetchMock.mockResolvedValueOnce(makeOkResponse())

    render(<AudioPlayer text="Hello" />)

    await act(async () => {
      fireEvent.click(screen.getByRole('button'))
    })

    await waitFor(() => {
      expect(currentAudioMock!.play).toHaveBeenCalled()
      expect(screen.getByText(PAUSE)).toBeDefined()
    })
  })

  it('renders playing aria-label and title', async () => {
    fetchMock.mockResolvedValueOnce(makeOkResponse())

    render(<AudioPlayer text="Hello" />)
    fireEvent.click(screen.getByRole('button'))

    await waitFor(() => {
      expect(screen.getByLabelText('ariaStop')).toBeDefined()
      expect(screen.getByTitle('stop')).toBeDefined()
    })
  })

  it('has playing-specific color class', async () => {
    fetchMock.mockResolvedValueOnce(makeOkResponse())

    render(<AudioPlayer text="Hello" />)

    await act(async () => {
      fireEvent.click(screen.getByRole('button'))
    })

    await waitFor(() => {
      const c = screen
        .getByRole('button')
        .className.split(/\s+/)
        .filter(Boolean)
      expect(c).toContain('text-fl-fg')
    })
  })

  // ───────────── LOADING ─────────────

  it('marks the named loading control busy without removing it from focus order', async () => {
    fetchMock.mockImplementationOnce(() => new Promise<Response>(() => {}))

    render(<AudioPlayer text="Hello" />)
    const play = screen.getByRole('button')
    play.focus()
    fireEvent.click(play)

    await waitFor(() => {
      expect(screen.getByText(LOADING)).toBeDefined()
      const loading = screen.getByRole('button', { name: 'loading' })
      expect(loading).toHaveAttribute('aria-disabled', 'true')
      expect(loading).toHaveAttribute('aria-busy', 'true')
      expect(loading).toBeEnabled()
      expect(loading).toHaveFocus()
    })
  })

  it('shows loading color class with pulse animation', async () => {
    fetchMock.mockImplementationOnce(() => new Promise<Response>(() => {}))

    render(<AudioPlayer text="Hello" />)
    fireEvent.click(screen.getByRole('button'))

    await waitFor(() => {
      const c = screen
        .getByRole('button')
        .className.split(/\s+/)
        .filter(Boolean)
      expect(c).toContain('motion-safe:animate-pulse')
      expect(c).toContain('text-fl-muted-3')
    })
  })

  it('is idempotent — does nothing when clicked during loading', async () => {
    fetchMock.mockImplementationOnce(() => new Promise<Response>(() => {}))

    render(<AudioPlayer text="Hello" />)
    const btn = screen.getByRole('button')

    fireEvent.click(btn)
    await waitFor(() => {
      expect(screen.getByText(LOADING)).toBeDefined()
    })

    fireEvent.click(btn)
    fireEvent.click(btn)
    expect(fetchMock).toHaveBeenCalledTimes(1)
  })

  // ───────────── STOP ─────────────

  it('pauses audio and returns to idle when clicked while playing', async () => {
    fetchMock.mockResolvedValueOnce(makeOkResponse())

    render(<AudioPlayer text="Hello" />)
    const btn = screen.getByRole('button')

    await act(async () => {
      fireEvent.click(btn)
    })

    await waitFor(() => {
      expect(screen.getByText(PAUSE)).toBeDefined()
    })

    await act(async () => {
      fireEvent.click(btn)
    })

    expect(currentAudioMock!.pause).toHaveBeenCalled()
    expect(screen.getByText(PLAY)).toBeDefined()
  })

  // ───────────── VOICE RESOLUTION ─────────────

  it('sends explicit voice prop in request body', async () => {
    useConfigStore.setState({ ttsProvider: 'openai' })
    fetchMock.mockResolvedValueOnce(makeOkResponse())

    render(<AudioPlayer text="Hello" voice="male" />)
    fireEvent.click(screen.getByRole('button'))

    await waitFor(() => {
      expect(fetchMock).toHaveBeenCalledWith(
        '/api/tts',
        expect.objectContaining({
          body: JSON.stringify({ text: 'Hello', voice: 'male' }),
        })
      )
    })
  })

  it('resolves voice from localStorage when no voice prop', async () => {
    useConfigStore.setState({ ttsProvider: 'openai' })
    localStorage.setItem('tts_voice', 'female')
    fetchMock.mockResolvedValueOnce(makeOkResponse())

    render(<AudioPlayer text="Hello" />)
    fireEvent.click(screen.getByRole('button'))

    await waitFor(() => {
      expect(fetchMock).toHaveBeenCalledWith(
        '/api/tts',
        expect.objectContaining({
          body: JSON.stringify({ text: 'Hello', voice: 'female' }),
        })
      )
    })
  })

  it('prioritizes voice prop over localStorage', async () => {
    useConfigStore.setState({ ttsProvider: 'openai' })
    localStorage.setItem('tts_voice', 'female')
    fetchMock.mockResolvedValueOnce(makeOkResponse())

    render(<AudioPlayer text="Hello" voice="male" />)
    fireEvent.click(screen.getByRole('button'))

    await waitFor(() => {
      expect(fetchMock).toHaveBeenCalledWith(
        '/api/tts',
        expect.objectContaining({
          body: JSON.stringify({ text: 'Hello', voice: 'male' }),
        })
      )
    })
  })

  it('sends no voice when neither prop nor localStorage is set', async () => {
    fetchMock.mockResolvedValueOnce(makeOkResponse())

    render(<AudioPlayer text="Hello" />)
    fireEvent.click(screen.getByRole('button'))

    await waitFor(() => {
      const body = JSON.parse(fetchMock.mock.calls[0][1].body)
      expect(body.voice).toBeUndefined()
    })
  })

  it('omits legacy OpenAI voices so synthesis uses the backend default', async () => {
    useConfigStore.setState({ ttsProvider: 'openai', openaiTtsVoice: 'male' })
    localStorage.setItem('tts_voice', 'nova')
    fetchMock.mockResolvedValueOnce(makeOkResponse())
    render(<AudioPlayer text="Hello" voice="coral" />)

    await act(async () => fireEvent.click(screen.getByRole('button')))

    expect(JSON.parse(fetchMock.mock.calls[0][1].body)).toEqual({
      text: 'Hello',
    })
    expect(localStorage.getItem('tts_voice')).toBe('nova')
    expect(screen.getByText(PAUSE)).toBeDefined()
  })

  it.each(['stored', 'explicit'])(
    'cancels pending OpenAI audio when the %s logical voice changes',
    async (source) => {
      useConfigStore.setState({ ttsProvider: 'openai' })
      localStorage.setItem('tts_voice', 'female')
      let finish!: (response: ReturnType<typeof makeOkResponse>) => void
      fetchMock.mockReturnValueOnce(
        new Promise((resolve) => {
          finish = resolve
        })
      )
      const { rerender } = render(
        <AudioPlayer
          text="Hello"
          voice={source === 'explicit' ? 'female' : undefined}
        />
      )
      fireEvent.click(screen.getByRole('button'))
      const signal = fetchMock.mock.calls[0][1].signal as AbortSignal
      if (source === 'stored') localStorage.setItem('tts_voice', 'male')
      rerender(
        <AudioPlayer
          text="Hello"
          voice={source === 'explicit' ? 'male' : undefined}
        />
      )
      await act(async () => finish(makeOkResponse()))

      expect(signal.aborted).toBe(true)
      expect(URL.createObjectURL).not.toHaveBeenCalled()
      expect(screen.getByText(PLAY)).toBeDefined()
    }
  )

  it('does not invalidate default OpenAI playback when ignored legacy preferences change', async () => {
    useConfigStore.setState({ ttsProvider: 'openai' })
    localStorage.setItem('tts_voice', 'nova')
    fetchMock.mockResolvedValueOnce(makeOkResponse())
    const { rerender } = render(<AudioPlayer text="Hello" />)
    await act(async () => fireEvent.click(screen.getByRole('button')))
    const signal = fetchMock.mock.calls[0][1].signal as AbortSignal
    localStorage.setItem('tts_voice', 'coral')
    rerender(<AudioPlayer text="Hello" />)

    expect(signal.aborted).toBe(false)
    expect(currentAudioMock!.pause).not.toHaveBeenCalled()
    expect(URL.revokeObjectURL).not.toHaveBeenCalled()
    expect(screen.getByText(PAUSE)).toBeDefined()
  })

  // ───────────── AUDIO ENDED ─────────────

  it('waits for the shared config load and plays the first request with the Gemini preference', async () => {
    useConfigStore.setState({ loaded: false, ttsProvider: 'local' })
    localStorage.setItem('tts_voice', 'female')
    localStorage.setItem('gemini_tts_voice', 'male')
    let finish!: (response: Response) => void
    fetchMock.mockReturnValueOnce(
      new Promise((resolve) => {
        finish = resolve
      })
    )
    fetchMock.mockResolvedValueOnce(makeOkResponse())
    const layoutLoad = useConfigStore.getState().load()
    render(<AudioPlayer text="Hello" />)
    fireEvent.click(screen.getByRole('button'))
    expect(fetchMock).toHaveBeenCalledTimes(1)
    expect(fetchMock.mock.calls[0][0]).toBe('/api/config')

    await act(async () => {
      finish(new Response(JSON.stringify({ tts_provider: 'gemini' })))
      await layoutLoad
    })

    await waitFor(() => expect(screen.getByText(PAUSE)).toBeDefined())
    expect(fetchMock).toHaveBeenCalledTimes(2)
    expect(JSON.parse(fetchMock.mock.calls[1][1].body).voice).toBe('male')
    expect(currentAudioMock!.play).toHaveBeenCalledTimes(1)
  })

  it('allows slow config, synthesis and audio transfer within the default budget', async () => {
    vi.useFakeTimers()
    try {
      useConfigStore.setState({ loaded: false })
      let configure!: (response: Response) => void
      let synthesize!: (response: ReturnType<typeof makeOkResponse>) => void
      let transfer!: (blob: Blob) => void
      const audioResponse = {
        ...makeOkResponse(),
        blob: () =>
          new Promise<Blob>((resolve) => {
            transfer = resolve
          }),
      }
      fetchMock
        .mockReturnValueOnce(
          new Promise<Response>((resolve) => {
            configure = resolve
          })
        )
        .mockReturnValueOnce(
          new Promise((resolve) => {
            synthesize = resolve
          })
        )
      const { unmount } = render(<AudioPlayer text="Hello" />)
      await act(async () => fireEvent.click(screen.getByRole('button')))
      await act(async () => vi.advanceTimersByTimeAsync(19_000))
      await act(async () =>
        configure(new Response(JSON.stringify({ tts_provider: 'gemini' })))
      )
      expect(fetchMock).toHaveBeenCalledTimes(2)
      const signal = fetchMock.mock.calls[1][1].signal as AbortSignal
      await act(async () => vi.advanceTimersByTimeAsync(50_000))
      await act(async () => synthesize(audioResponse))
      await act(async () => vi.advanceTimersByTimeAsync(10_000))
      expect(signal.aborted).toBe(false)
      expect(screen.getByText(LOADING)).toBeDefined()
      await act(async () =>
        transfer(new Blob(['audio'], { type: 'audio/wav' }))
      )
      expect(screen.getByText(PAUSE)).toBeDefined()
      await act(async () => vi.advanceTimersByTimeAsync(20_000))
      expect(signal.aborted).toBe(false)
      expect(currentAudioMock!.play).toHaveBeenCalledTimes(1)
      unmount()
    } finally {
      vi.useRealTimers()
    }
  })

  it.each([
    { timeoutMs: undefined, budget: 90_000 },
    { timeoutMs: 75_000, budget: 75_000 },
  ])(
    'enforces the default or overridden budget $budget',
    async ({ timeoutMs, budget }) => {
      vi.useFakeTimers()
      try {
        fetchMock.mockImplementation(
          (_, { signal }: RequestInit) =>
            new Promise((_, reject) => {
              signal!.addEventListener('abort', () => reject(signal!.reason))
            })
        )
        const { unmount } = render(
          <AudioPlayer
            text="Hello"
            timeoutMs={timeoutMs}
            audioUrl={timeoutMs ? '/api/tts/tour/en/step1' : undefined}
            audioMethod="POST"
          />
        )
        await act(async () => fireEvent.click(screen.getByRole('button')))
        const signal = fetchMock.mock.calls[0][1].signal as AbortSignal
        await act(async () => vi.advanceTimersByTimeAsync(budget - 1))
        expect(signal.aborted).toBe(false)
        expect(screen.getByText(LOADING)).toBeDefined()
        await act(async () => vi.advanceTimersByTimeAsync(1))
        expect(signal.aborted).toBe(true)
        expect(screen.getByText(ERROR)).toBeDefined()
        unmount()
      } finally {
        vi.useRealTimers()
      }
    }
  )

  it.each(['unmount', 'timeout', 'failure'])(
    'does not synthesize after config %s',
    async (outcome) => {
      useConfigStore.setState({ loaded: false })
      localStorage.setItem('tts_voice', 'female')
      let finish!: (response: Response) => void
      fetchMock.mockReturnValueOnce(
        new Promise((resolve) => {
          finish = resolve
        })
      )
      const { unmount } = render(<AudioPlayer text="Hello" timeoutMs={1} />)
      fireEvent.click(screen.getByRole('button'))
      if (outcome === 'unmount') unmount()
      if (outcome === 'timeout')
        await waitFor(() => expect(screen.getByText(ERROR)).toBeDefined())
      await act(async () =>
        finish(
          outcome === 'failure'
            ? new Response('', { status: 503 })
            : new Response(JSON.stringify({ tts_provider: 'gemini' }))
        )
      )
      expect(fetchMock).toHaveBeenCalledTimes(1)
      expect(URL.createObjectURL).not.toHaveBeenCalled()
      if (outcome === 'failure') expect(screen.getByText(ERROR)).toBeDefined()
    }
  )

  it.each([
    ['gemini', 'nova', 'male'],
    ['openai', 'nova', 'female'],
  ])(
    'uses only a compatible preference for %s',
    async (provider, explicit, expected) => {
      useConfigStore.setState({ ttsProvider: provider })
      localStorage.setItem('tts_voice', 'female')
      localStorage.setItem('gemini_tts_voice', 'male')
      fetchMock.mockResolvedValueOnce(makeOkResponse())
      render(<AudioPlayer text="Hello" voice={explicit} />)

      await act(async () => fireEvent.click(screen.getByRole('button')))

      expect(JSON.parse(fetchMock.mock.calls[0][1].body).voice).toBe(expected)
    }
  )

  it('cancels pending audio on a provider change even without a selected voice', async () => {
    let resolve!: (response: ReturnType<typeof makeOkResponse>) => void
    fetchMock.mockReturnValueOnce(
      new Promise((done) => {
        resolve = done
      })
    )
    useConfigStore.setState({ ttsProvider: 'openai' })
    render(<AudioPlayer text="Hello" />)
    fireEvent.click(screen.getByRole('button'))
    const signal = fetchMock.mock.calls[0][1].signal as AbortSignal

    act(() => useConfigStore.setState({ ttsProvider: 'gemini' }))
    await act(async () => resolve(makeOkResponse()))

    expect(signal.aborted).toBe(true)
    expect(URL.createObjectURL).not.toHaveBeenCalled()
    expect(screen.getByText(PLAY)).toBeDefined()
  })

  it('revokes object URL and returns to idle when audio ends', async () => {
    fetchMock.mockResolvedValueOnce(makeOkResponse())

    render(<AudioPlayer text="Hello" />)

    await act(async () => {
      fireEvent.click(screen.getByRole('button'))
    })

    await waitFor(() => {
      expect(screen.getByText(PAUSE)).toBeDefined()
    })

    await act(async () => {
      currentAudioMock!.onended!()
    })

    expect(revokeCalls).toContain('blob:fake-url-1')
    expect(screen.getByText(PLAY)).toBeDefined()
  })

  // ───────────── ERROR: HTTP ─────────────

  it('shows error on non-ok HTTP response then recovers after 2s', async () => {
    vi.useFakeTimers()
    fetchMock.mockResolvedValueOnce({ ok: false, status: 500 })

    render(<AudioPlayer text="Hello" />)

    await act(async () => {
      fireEvent.click(screen.getByRole('button'))
    })

    expect(screen.getByText(ERROR)).toBeDefined()
    expect(screen.getByRole('button', { name: 'retry' })).toBeEnabled()
    const c = screen.getByRole('button').className.split(/\s+/).filter(Boolean)
    expect(c).toContain('text-fl-error-fg')

    act(() => {
      vi.advanceTimersByTime(2000)
    })

    expect(screen.getByText(PLAY)).toBeDefined()
    vi.useRealTimers()
  })

  it('shows error on network failure then recovers after 2s', async () => {
    vi.useFakeTimers()
    fetchMock.mockRejectedValueOnce(new Error('Network error'))

    render(<AudioPlayer text="Hello" />)

    await act(async () => {
      fireEvent.click(screen.getByRole('button'))
    })

    expect(screen.getByText(ERROR)).toBeDefined()
    const c = screen.getByRole('button').className.split(/\s+/).filter(Boolean)
    expect(c).toContain('text-fl-error-fg')

    act(() => {
      vi.advanceTimersByTime(2000)
    })

    expect(screen.getByText(PLAY)).toBeDefined()
    vi.useRealTimers()
  })

  // ───────────── ERROR: AUDIO PLAYBACK ─────────────

  it('shows error when audio onerror fires then recovers after 2s', async () => {
    // Phase 1: real timers for click→fetch→play transition
    fetchMock.mockResolvedValueOnce(makeOkResponse())

    render(<AudioPlayer text="Hello" />)

    await act(async () => {
      fireEvent.click(screen.getByRole('button'))
    })

    await waitFor(() => {
      expect(screen.getByText(PAUSE)).toBeDefined()
    })

    // Phase 2: fake timers for onerror + 2s recovery timeout
    vi.useFakeTimers()

    act(() => {
      currentAudioMock!.onerror!()
    })

    expect(screen.getByText(ERROR)).toBeDefined()

    act(() => {
      vi.advanceTimersByTime(2000)
    })

    expect(screen.getByText(PLAY)).toBeDefined()
    vi.useRealTimers()
  })

  // ───────────── UNMOUNT ─────────────

  it.each(['before retry', 'after retry'] as const)(
    'keeps a retry playing when onerror is followed by play rejection %s',
    async (rejectionTiming) => {
      vi.useFakeTimers()
      try {
        const failedAudio = makeAudioMock()
        const retryAudio = makeAudioMock()
        let rejectPlay!: (error: Error) => void
        failedAudio.play.mockImplementation(
          () =>
            new Promise<void>((_, reject) => {
              rejectPlay = reject
            })
        )
        const audioConstructor = vi.fn(function () {
          return retryAudio
        })
        audioConstructor.mockImplementationOnce(function () {
          return failedAudio
        })
        globalThis.Audio = audioConstructor as unknown as typeof Audio
        fetchMock.mockResolvedValue(makeOkResponse())
        const { unmount } = render(<AudioPlayer text="Hello" />)

        await act(async () => {
          fireEvent.click(screen.getByRole('button'))
        })
        act(() => {
          failedAudio.onerror!()
        })
        expect(screen.getByText(ERROR)).toBeDefined()
        if (rejectionTiming === 'before retry') {
          await act(async () => {
            rejectPlay(new Error('Playback failed'))
          })
        }
        expect(vi.getTimerCount()).toBe(1)

        await act(async () => {
          fireEvent.click(screen.getByRole('button'))
        })
        expect(screen.getByText(PAUSE)).toBeDefined()
        if (rejectionTiming === 'after retry') {
          await act(async () => {
            rejectPlay(new Error('Playback failed'))
          })
        }
        act(() => {
          vi.advanceTimersByTime(2500)
        })
        expect(screen.getByText(PAUSE)).toBeDefined()
        expect(retryAudio.pause).not.toHaveBeenCalled()

        // The next click stops the retry instead of starting overlapping audio.
        fireEvent.click(screen.getByRole('button'))
        expect(screen.getByText(PLAY)).toBeDefined()
        expect(retryAudio.pause).toHaveBeenCalledTimes(1)
        expect(audioConstructor).toHaveBeenCalledTimes(2)
        expect(fetchMock).toHaveBeenCalledTimes(2)
        expect(revokeCalls).toEqual(['blob:fake-url-1', 'blob:fake-url-2'])
        unmount()
        expect(vi.getTimerCount()).toBe(0)
      } finally {
        vi.useRealTimers()
      }
    }
  )

  it('clears recovery after both playback error paths when unmounted', async () => {
    vi.useFakeTimers()
    try {
      const audio = makeAudioMock()
      audio.play.mockImplementation(() => {
        audio.onerror!()
        return Promise.reject(new Error('Playback failed'))
      })
      globalThis.Audio = function () {
        return audio
      } as unknown as typeof Audio
      fetchMock.mockResolvedValue(makeOkResponse())
      const { unmount } = render(<AudioPlayer text="Hello" />)
      await act(async () => {
        fireEvent.click(screen.getByRole('button'))
      })
      expect(screen.getByText(ERROR)).toBeDefined()
      expect(audio.pause).toHaveBeenCalledTimes(1)
      expect(revokeCalls).toEqual(['blob:fake-url-1'])
      unmount()
      expect(vi.getTimerCount()).toBe(0)
    } finally {
      vi.useRealTimers()
    }
  })

  it.each(['fetch', 'blob'] as const)(
    'reports the deadline even when %s ignores abort and discards late audio',
    async (stage) => {
      vi.useFakeTimers()
      try {
        let deliver!: () => void
        const response = makeOkResponse()
        if (stage === 'fetch') {
          fetchMock.mockReturnValueOnce(
            new Promise((resolve) => {
              deliver = () => resolve(response)
            })
          )
        } else {
          response.blob = () =>
            new Promise<Blob>((resolve) => {
              deliver = () => resolve(new Blob(['audio']))
            })
          fetchMock.mockResolvedValueOnce(response)
        }
        const { unmount } = render(<AudioPlayer text="Hello" timeoutMs={100} />)
        await act(async () => fireEvent.click(screen.getByRole('button')))
        const signal = fetchMock.mock.calls[0][1].signal as AbortSignal
        await act(async () => vi.advanceTimersByTimeAsync(100))
        expect(signal.aborted).toBe(true)
        expect(screen.getByText(ERROR)).toBeDefined()
        await act(async () => deliver())
        expect(URL.createObjectURL).not.toHaveBeenCalled()
        expect(currentAudioMock!.play).not.toHaveBeenCalled()
        expect(screen.getByText(ERROR)).toBeDefined()
        await act(async () => vi.advanceTimersByTimeAsync(2000))
        expect(screen.getByText(PLAY)).toBeDefined()
        unmount()
      } finally {
        vi.useRealTimers()
      }
    }
  )

  it('still reports a request timeout and recovers', async () => {
    vi.useFakeTimers()
    try {
      fetchMock.mockImplementation(
        (_, { signal }: RequestInit) =>
          new Promise((_, reject) => {
            signal!.addEventListener('abort', () =>
              reject(new DOMException('Aborted', 'AbortError'))
            )
          })
      )
      const { unmount } = render(<AudioPlayer text="Hello" timeoutMs={100} />)
      await act(async () => {
        fireEvent.click(screen.getByRole('button'))
      })
      await act(async () => {
        await vi.advanceTimersByTimeAsync(100)
      })
      expect(screen.getByText(ERROR)).toBeDefined()
      act(() => {
        vi.advanceTimersByTime(2000)
      })
      expect(screen.getByText(PLAY)).toBeDefined()
      unmount()
    } finally {
      vi.useRealTimers()
    }
  })

  it('unmounts without throwing while idle', () => {
    const { unmount } = render(<AudioPlayer text="Hello" />)
    expect(() => unmount()).not.toThrow()
  })

  it('unmounts without throwing while loading', () => {
    // Use a promise that never settles so the component stays in loading state
    fetchMock.mockImplementationOnce(() => new Promise<Response>(() => {}))

    const { unmount } = render(<AudioPlayer text="Hello" />)

    act(() => {
      fireEvent.click(screen.getByRole('button'))
    })

    // After act flushes, React has committed the 'loading' state
    expect(screen.getByText(LOADING)).toBeDefined()
    expect(() => unmount()).not.toThrow()
  })

  it('unmounts without throwing while playing', async () => {
    fetchMock.mockResolvedValueOnce(makeOkResponse())

    const { unmount } = render(<AudioPlayer text="Hello" />)

    await act(async () => {
      fireEvent.click(screen.getByRole('button'))
    })

    await waitFor(() => {
      expect(screen.getByText(PAUSE)).toBeDefined()
    })

    expect(() => unmount()).not.toThrow()
  })

  it('unmounts without throwing while in error state', async () => {
    vi.useFakeTimers()
    fetchMock.mockRejectedValueOnce(new Error('fail'))

    const { unmount } = render(<AudioPlayer text="Hello" />)

    await act(async () => {
      fireEvent.click(screen.getByRole('button'))
    })

    expect(screen.getByText(ERROR)).toBeDefined()
    expect(() => unmount()).not.toThrow()

    vi.useRealTimers()
  })

  // ───────────── MULTIPLE INSTANCES ─────────────

  it('two instances work independently', async () => {
    fetchMock.mockResolvedValueOnce(makeOkResponse())
    fetchMock.mockResolvedValueOnce(makeOkResponse())

    render(
      <>
        <AudioPlayer text="Item A" />
        <AudioPlayer text="Item B" />
      </>
    )

    const buttons = screen.getAllByRole('button')
    expect(buttons).toHaveLength(2)

    // Start A
    await act(async () => {
      fireEvent.click(buttons[0])
    })
    await waitFor(() => {
      expect(buttons[0].textContent).toBe(PAUSE)
    })

    // Start B
    await act(async () => {
      fireEvent.click(buttons[1])
    })
    await waitFor(() => {
      expect(buttons[1].textContent).toBe(PAUSE)
    })

    // Stop A — B should keep playing
    await act(async () => {
      fireEvent.click(buttons[0])
    })
    // Note: each click creates a fresh Audio(), so after pausing A,
    // its audioRef is set to null. The next click on A would create a new audio.
    // currentAudioMock here points to the LAST-created Audio (B's), but
    // A's pause was called on the previous Audio instance. We can't assert
    // on currentAudioMock.pause because it got overwritten when B started.
    // Instead verify via UI state.
    expect(buttons[0].textContent).toBe(PLAY)
    expect(buttons[1].textContent).toBe(PAUSE)
  })

  it('two instances send independent requests with correct text', async () => {
    fetchMock.mockResolvedValueOnce(makeOkResponse())
    fetchMock.mockResolvedValueOnce(makeOkResponse())

    render(
      <>
        <AudioPlayer text="First text" />
        <AudioPlayer text="Second text" />
      </>
    )

    const buttons = screen.getAllByRole('button')

    await act(async () => {
      fireEvent.click(buttons[0])
    })
    await act(async () => {
      fireEvent.click(buttons[1])
    })

    await waitFor(() => {
      expect(fetchMock).toHaveBeenCalledTimes(2)
    })

    const bodies = fetchMock.mock.calls.map((call: any[]) =>
      JSON.parse(call[1].body)
    )
    expect(bodies[0].text).toBe('First text')
    expect(bodies[1].text).toBe('Second text')
  })

  // ───────────── RE-PLAY ─────────────

  it('can re-play after audio ends', async () => {
    fetchMock.mockResolvedValue(makeOkResponse())

    render(<AudioPlayer text="Hello" />)
    const btn = screen.getByRole('button')

    // First play
    await act(async () => {
      fireEvent.click(btn)
    })
    await waitFor(() => {
      expect(screen.getByText(PAUSE)).toBeDefined()
    })

    // Audio ends
    await act(async () => {
      currentAudioMock!.onended!()
    })
    await waitFor(() => {
      expect(screen.getByText(PLAY)).toBeDefined()
    })
    expect(revokeCalls).toContain('blob:fake-url-1')

    // Second play
    await act(async () => {
      fireEvent.click(btn)
    })
    await waitFor(() => {
      expect(screen.getByText(PAUSE)).toBeDefined()
    })
    expect(fetchMock).toHaveBeenCalledTimes(2)
  })

  it('can re-play after error recovery', async () => {
    vi.useFakeTimers()

    fetchMock.mockRejectedValueOnce(new Error('fail'))

    render(<AudioPlayer text="Hello" />)
    const btn = screen.getByRole('button')

    await act(async () => {
      fireEvent.click(btn)
    })
    expect(screen.getByText(ERROR)).toBeDefined()

    act(() => {
      vi.advanceTimersByTime(2000)
    })
    expect(screen.getByText(PLAY)).toBeDefined()

    vi.useRealTimers()
    fetchMock.mockResolvedValueOnce(makeOkResponse())

    await act(async () => {
      fireEvent.click(btn)
    })
    await waitFor(() => {
      expect(screen.getByText(PAUSE)).toBeDefined()
    })
    expect(fetchMock).toHaveBeenCalledTimes(2)
  })

  // ───────────── EDGE CASES ─────────────

  it('handles long text without crashing', async () => {
    fetchMock.mockResolvedValueOnce(makeOkResponse())

    const longText = 'A'.repeat(5000)
    render(<AudioPlayer text={longText} />)

    await act(async () => {
      fireEvent.click(screen.getByRole('button'))
    })

    await waitFor(() => {
      expect(screen.getByText(PAUSE)).toBeDefined()
    })

    expect(fetchMock).toHaveBeenCalledWith(
      '/api/tts',
      expect.objectContaining({
        body: expect.stringContaining('A'.repeat(5000)),
      })
    )
  })

  it('clears audioRef on pause so a fresh Audio is created next play', async () => {
    fetchMock.mockResolvedValue(makeOkResponse())

    render(<AudioPlayer text="Hello" />)
    const btn = screen.getByRole('button')

    // Play
    await act(async () => {
      fireEvent.click(btn)
    })
    await waitFor(() => {
      expect(screen.getByText(PAUSE)).toBeDefined()
    })

    // Pause
    await act(async () => {
      fireEvent.click(btn)
    })
    expect(screen.getByText(PLAY)).toBeDefined()

    // Play again — should trigger a new fetch
    await act(async () => {
      fireEvent.click(btn)
    })
    await waitFor(() => {
      expect(screen.getByText(PAUSE)).toBeDefined()
    })
    expect(fetchMock).toHaveBeenCalledTimes(2)
  })
})
