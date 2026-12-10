import { describe, it, expect, vi, beforeEach } from 'vitest'
import { renderHook, act } from '@testing-library/react'
import { useAuthStore } from '@/store/auth'

const mockPush = vi.fn()

vi.mock('next/navigation', () => ({
  useRouter: () => ({
    push: mockPush,
    replace: vi.fn(),
    refresh: vi.fn(),
    back: vi.fn(),
    forward: vi.fn(),
    prefetch: vi.fn(),
  }),
  usePathname: () => '/',
  useSearchParams: () => new URLSearchParams(),
}))

vi.mock('@/lib/api', () => ({
  apiFetch: vi.fn(),
}))

describe('useLogout', () => {
  beforeEach(() => {
    vi.clearAllMocks()
  })

  it.each([204, 503])(
    'completes local logout after HTTP %s',
    async (status) => {
      useAuthStore.getState().startSession('original-token')
      const { apiFetch } = await import('@/lib/api')
      vi.mocked(apiFetch).mockResolvedValueOnce(new Response(null, { status }))

      const { useLogout } = await import('@/hooks/useLogout')
      const { result } = renderHook(() => useLogout())

      act(() => result.current.show())
      await act(() => result.current.confirm())

      expect(apiFetch).toHaveBeenCalledWith('/api/auth/logout', {
        method: 'POST',
        signal: expect.any(AbortSignal),
      })
      expect(mockPush).toHaveBeenCalledWith('/login')
      expect(useAuthStore.getState().accessToken).toBeNull()
    }
  )

  it('does not close a replacement session when an earlier logout completes', async () => {
    const { apiFetch } = await import('@/lib/api')
    const { useLogout } = await import('@/hooks/useLogout')
    const { promise, resolve } = Promise.withResolvers<Response>()
    vi.mocked(apiFetch).mockReturnValueOnce(promise)
    const { result } = renderHook(() => useLogout())
    act(() => result.current.show())
    act(() => {
      void result.current.confirm()
      void result.current.confirm()
      result.current.cancel()
    })
    expect(result.current.confirming).toBe(true)
    expect(apiFetch).toHaveBeenCalledTimes(1)
    act(() => useAuthStore.getState().startSession('new-session'))
    expect(result.current.open).toBe(false)
    await act(async () => resolve(new Response(null, { status: 204 })))
    expect(mockPush).not.toHaveBeenCalled()
    expect(useAuthStore.getState().accessToken).toBe('new-session')
  })

  it('clears the in-memory session if browser storage cannot be updated', async () => {
    useAuthStore.getState().startSession('original-token')
    const { apiFetch } = await import('@/lib/api')
    vi.mocked(apiFetch).mockResolvedValueOnce(
      new Response(null, { status: 204 })
    )
    const removeItem = vi
      .spyOn(window.localStorage, 'removeItem')
      .mockImplementation(() => {
        throw new DOMException('Storage unavailable', 'SecurityError')
      })
    try {
      const { useLogout } = await import('@/hooks/useLogout')
      const { result } = renderHook(() => useLogout())
      act(() => result.current.show())
      await act(() => result.current.confirm())
      expect(useAuthStore.getState().accessToken).toBeNull()
      expect(mockPush).toHaveBeenCalledWith('/login')
    } finally {
      removeItem.mockRestore()
    }
  })
})
