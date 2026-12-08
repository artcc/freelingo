import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

describe('initial browser locale', () => {
  const reload = vi.fn()

  beforeEach(() => {
    vi.resetModules()
    reload.mockClear()
    vi.stubGlobal('location', { reload })
    vi.spyOn(navigator, 'languages', 'get').mockReturnValue(['zh', 'fr-CA'])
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

  it.each([
    ['cs-CZ', 'cs'],
    ['ja-JP', 'ja'],
    ['ko-KR', 'ko'],
    ['KO', 'ko'],
    ['zh-CN', 'zh-Hans'],
    ['zh-TW', 'zh-Hant'],
    ['zh-HK', 'zh-Hant'],
    ['zh-MO', 'zh-Hant'],
    ['zh-Hant-CN', 'zh-Hant'],
    ['zh-Hans-TW', 'zh-Hans'],
  ])('stores %s as the canonical %s cookie', async (tag, locale) => {
    vi.spyOn(navigator, 'languages', 'get').mockReturnValue([tag, 'fr'])
    await import('@/instrumentation-client')
    expect(document.cookie.split('; ')).toContain(`NEXT_LOCALE=${locale}`)
    expect(reload).toHaveBeenCalledOnce()
  })

  it('retains the server locale for a bare Chinese language preference', async () => {
    vi.spyOn(navigator, 'languages', 'get').mockReturnValue(['zh'])
    await import('@/instrumentation-client')
    expect(document.cookie).not.toContain('NEXT_LOCALE=')
    expect(document.cookie).toContain('LOCALE_DETECTED=1')
    expect(reload).not.toHaveBeenCalled()
  })

  it.each(['en', 'es', 'zh-Hans', 'zh-Hant', 'ja', 'ko', 'cs'])(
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

  it.each([
    ['cs-CZ', ['xx', 'fr-CA', 'cs-CZ'], 'fr'],
    ['CS', ['xx', 'cs-CZ', 'fr-CA'], 'cs'],
    ['ja-JP', ['ko-KR', 'fr-CA', 'ja-JP'], 'ko'],
    ['ko-KR', ['xx', 'fr-CA', 'ko-KR'], 'fr'],
  ] as const)(
    'replaces a stale %s cookie using the first supported browser preference',
    async (cookie, preferences, expected) => {
      document.cookie = `NEXT_LOCALE=${cookie};path=/`
      vi.spyOn(navigator, 'languages', 'get').mockReturnValue(preferences)
      await import('@/instrumentation-client')
      expect(document.cookie.split('; ')).toContain(`NEXT_LOCALE=${expected}`)
      expect(reload).toHaveBeenCalledOnce()
    }
  )

  it.each([
    ['ja-JP', 'ja'],
    ['cs-CZ', 'cs'],
  ])(
    'uses navigator.language %s when the list is empty without reloading matching HTML',
    async (tag, locale) => {
      vi.spyOn(navigator, 'languages', 'get').mockReturnValue([])
      vi.spyOn(navigator, 'language', 'get').mockReturnValue(tag)
      document.documentElement.lang = locale
      await import('@/instrumentation-client')
      expect(document.cookie.split('; ')).toContain(`NEXT_LOCALE=${locale}`)
      expect(reload).not.toHaveBeenCalled()
    }
  )
})
