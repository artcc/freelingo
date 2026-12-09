import { act, cleanup, renderHook } from '@testing-library/react'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import { StrictMode } from 'react'
import { useExerciseAnalytics } from '@/hooks/useExerciseAnalytics'
import { useAuthStore } from '@/store/auth'
import { useLanguageStore } from '@/store/language'
import { getLanguageByCode } from '@/lib/target-languages'
import { useConfigStore } from '@/store/config'

const context = { study_plan_id: 8, target_language: 'en-GB', level: 'A1' }

function loadLanguage({
  study_plan_id,
  target_language,
  level,
}: typeof context) {
  useLanguageStore.setState({
    activeLanguage: getLanguageByCode(target_language) ?? null,
    userLanguages: [
      {
        target_language,
        is_active: true,
        plan: {
          id: study_plan_id,
          cefr_level: level,
          progress_day: 0,
          total_days: 48,
          completion_pct: 0,
        },
        progress: null,
      },
    ],
    needsRefresh: false,
    isSwitching: false,
  })
}

beforeEach(() => {
  useConfigStore.setState({ loaded: true, analyticsEnabled: true })
  vi.stubGlobal(
    'fetch',
    vi.fn().mockResolvedValue(new Response(null, { status: 204 }))
  )
  useAuthStore.getState().startSession('token')
  loadLanguage(context)
})

afterEach(() => {
  cleanup()
  useConfigStore.setState({ analyticsEnabled: false })
  vi.unstubAllGlobals()
})

describe.each(['listening', 'reading'] as const)('%s analytics', (feature) => {
  it.each([true, false])(
    'creates no nonce or signal when disabled (config loaded: %s)',
    (loaded) => {
      useConfigStore.setState({ loaded, analyticsEnabled: false })
      const uuid = vi.spyOn(crypto, 'randomUUID')
      const { result } = renderHook(() => useExerciseAnalytics(feature))
      act(() => result.current.start(42, context, false))
      expect(uuid).not.toHaveBeenCalled()
      expect(fetch).not.toHaveBeenCalled()
      expect(result.current.headers()).toEqual({})
    }
  )

  it('drops the header and cancels its signal when disabled mid-attempt', () => {
    const { result } = renderHook(() => useExerciseAnalytics(feature))
    act(() => result.current.start(42, context, false))
    const signal = vi.mocked(fetch).mock.calls[0][1]?.signal
    act(() => useConfigStore.setState({ analyticsEnabled: false }))
    expect(signal?.aborted).toBe(true)
    expect(result.current.headers()).toEqual({})
    act(() => result.current.start(42, context, false))
    expect(fetch).toHaveBeenCalledTimes(1)
  })

  it('clears pending telemetry across a batched disable and reactivation in Strict Mode', () => {
    vi.mocked(fetch).mockImplementation((_url, options) => {
      const signal = options!.signal!
      return new Promise<Response>((_resolve, reject) => {
        signal.throwIfAborted()
        signal.addEventListener('abort', () => reject(signal.reason), {
          once: true,
        })
      })
    })
    const { result, unmount } = renderHook(
      () => useExerciseAnalytics(feature),
      {
        wrapper: StrictMode,
      }
    )
    act(() => result.current.start(42, context, false))
    const first = result.current.headers()['X-Exercise-Attempt']
    const signal = vi.mocked(fetch).mock.calls[0][1]?.signal
    expect(first).toBeTruthy()
    expect(signal?.aborted).toBe(false)
    act(() => {
      useConfigStore.setState({ analyticsEnabled: false })
      useConfigStore.setState({ analyticsEnabled: true })
      expect(signal?.aborted).toBe(true)
      expect(result.current.headers()).toEqual({})
    })
    expect(fetch).toHaveBeenCalledTimes(1)
    act(() => result.current.start(42, context, false))
    expect(fetch).toHaveBeenCalledTimes(2)
    expect(result.current.headers()['X-Exercise-Attempt']).toBeTruthy()
    expect(result.current.headers()['X-Exercise-Attempt']).not.toBe(first)
    const nextSignal = vi.mocked(fetch).mock.calls[1][1]?.signal
    expect(nextSignal?.aborted).toBe(false)
    unmount()
    expect(nextSignal?.aborted).toBe(true)
  })

  it('waits for interaction and uses one nonpersistent operation UUID until reset', () => {
    const { result, unmount } = renderHook(() => useExerciseAnalytics(feature))
    expect(fetch).not.toHaveBeenCalled()
    expect(result.current.headers()).toEqual({})
    act(() => {
      result.current.start(42, context, false)
      result.current.start(42, context, false)
    })
    expect(fetch).toHaveBeenCalledTimes(1)
    const first = result.current.headers()['X-Exercise-Attempt']
    expect(first).toMatch(/^[0-9a-f-]{36}$/)
    const options = vi.mocked(fetch).mock.calls[0][1]!
    expect(new Headers(options.headers).get('X-Exercise-Attempt')).toBe(first)
    expect(JSON.parse(String(options.body))).toEqual({
      exercise_id: 42,
      context,
      replay: false,
    })
    expect(localStorage.setItem).not.toHaveBeenCalled()
    act(() => {
      result.current.reset()
      result.current.start(42, context, true)
    })
    expect(options.signal?.aborted).toBe(true)
    expect(fetch).toHaveBeenCalledTimes(2)
    expect(result.current.headers()['X-Exercise-Attempt']).not.toBe(first)
    const replay = vi.mocked(fetch).mock.calls[1][1]!
    expect(JSON.parse(String(replay.body)).replay).toBe(true)
    unmount()
    expect(replay.signal?.aborted).toBe(true)
  })

  it.each(['401', 'transport'])(
    'ignores %s errors without auth refresh',
    async (failure) => {
      if (failure === 'transport')
        vi.mocked(fetch).mockRejectedValue(new TypeError('Unavailable'))
      else
        vi.mocked(fetch).mockResolvedValue(new Response(null, { status: 401 }))
      const { result } = renderHook(() => useExerciseAnalytics(feature))
      await act(async () => result.current.start(42, context, false))
      expect(useAuthStore.getState().accessToken).toBe('token')
      expect(fetch).toHaveBeenCalledTimes(1)
      expect(vi.mocked(fetch).mock.calls[0][0]).toBe(`/api/${feature}/started`)
      expect(result.current.headers()['X-Exercise-Attempt']).toBeTruthy()
    }
  )

  it('rejects stale context and never reuses an operation in a new auth session', () => {
    const { result } = renderHook(() => useExerciseAnalytics(feature))
    act(() => result.current.start(42, { ...context, study_plan_id: 9 }, false))
    expect(fetch).not.toHaveBeenCalled()
    act(() => result.current.start(42, context, false))
    const first = result.current.headers()['X-Exercise-Attempt']
    const signal = vi.mocked(fetch).mock.calls[0][1]?.signal
    act(() => useAuthStore.getState().startSession('new-token'))
    expect(signal?.aborted).toBe(true)
    expect(result.current.headers()).toEqual({})
    act(() => result.current.start(42, context, false))
    expect(fetch).toHaveBeenCalledTimes(1)

    const next = { study_plan_id: 12, target_language: 'de-DE', level: 'B1' }
    act(() => loadLanguage(next))
    act(() => result.current.start(42, context, false))
    expect(fetch).toHaveBeenCalledTimes(1)
    act(() => result.current.start(57, next, false))
    expect(fetch).toHaveBeenCalledTimes(2)
    const nextAttempt = result.current.headers()['X-Exercise-Attempt']
    expect(nextAttempt).toMatch(/^[0-9a-f-]{36}$/)
    expect(nextAttempt).not.toBe(first)
    const options = vi.mocked(fetch).mock.calls[1][1]!
    expect(new Headers(options.headers).get('Authorization')).toBe(
      'Bearer new-token'
    )
    expect(JSON.parse(String(options.body))).toEqual({
      exercise_id: 57,
      context: next,
      replay: false,
    })
  })
})
