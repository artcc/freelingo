import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

describe('initial browser locale', () => {
  const reload = vi.fn()

  beforeEach(() => {
    vi.resetModules()
    reload.mockClear()
    vi.stubGlobal('location', { reload })
    vi.spyOn(navigator, 'languages', 'get').mockReturnValue(['zh-TW', 'fr-CA'])
    document.documentElement.lang = 'en'
  })

  afterEach(() => {
    vi.unstubAllGlobals()
    document.cookie = 'NEXT_LOCALE=;path=/;max-age=0'
    document.cookie = 'LOCALE_DETECTED=;path=/;max-age=0'
    document.documentElement.removeAttribute('lang')
  })

  it('uses the next available preference and marks detection before reloading', async () => {
    await import('@/instrumentation-client')
    expect(document.cookie).toContain('NEXT_LOCALE=fr')
    expect(document.cookie).toContain('LOCALE_DETECTED=1')
    expect(reload).toHaveBeenCalledOnce()
  })

  it('stores the supported script rather than the browser region', async () => {
    vi.spyOn(navigator, 'languages', 'get').mockReturnValue(['zh-CN', 'fr'])
    await import('@/instrumentation-client')
    expect(document.cookie).toContain('NEXT_LOCALE=zh-Hans')
    expect(reload).toHaveBeenCalledOnce()
  })

  it.each(['en', 'es', 'zh-Hans'])(
    'preserves an explicit %s cookie without a marker',
    async (locale) => {
      document.cookie = `NEXT_LOCALE=${locale};path=/`
      await import('@/instrumentation-client')
      expect(document.cookie).toContain(`NEXT_LOCALE=${locale}`)
      expect(reload).not.toHaveBeenCalled()
    }
  )

  it('does not repeat detection after it has been marked', async () => {
    document.cookie = 'LOCALE_DETECTED=1;path=/'
    await import('@/instrumentation-client')
    expect(document.cookie).not.toContain('NEXT_LOCALE=')
    expect(reload).not.toHaveBeenCalled()
  })

  it('uses navigator.language when the list is empty without reloading matching HTML', async () => {
    vi.spyOn(navigator, 'languages', 'get').mockReturnValue([])
    vi.spyOn(navigator, 'language', 'get').mockReturnValue('fr-CA')
    document.documentElement.lang = 'fr'
    await import('@/instrumentation-client')
    expect(document.cookie).toContain('NEXT_LOCALE=fr')
    expect(reload).not.toHaveBeenCalled()
  })
})
