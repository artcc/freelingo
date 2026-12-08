import { describe, expect, it } from 'vitest'
import {
  isSupportedLocale,
  localeFromLanguageTag,
  NATIVE_LANGUAGES,
} from '@/lib/locales'

describe.each([
  { code: 'ko', browserTags: ['KO', 'ko-KR', 'ko-KP'] },
  { code: 'cs', browserTags: ['CS', 'cs-CZ', 'CS_cz'] },
])('$code language codes', ({ code, browserTags }) => {
  it('only registers the canonical account code, independently of browser tags', () => {
    expect(NATIVE_LANGUAGES).toContain(code)
    expect(isSupportedLocale(code)).toBe(true)
    for (const tag of browserTags) {
      expect(NATIVE_LANGUAGES).not.toContain(tag)
      expect(isSupportedLocale(tag)).toBe(false)
      expect(localeFromLanguageTag(tag)).toBe(code)
    }
  })
})

describe('Chinese browser language tags', () => {
  it.each([
    ['zh-Hans', 'zh-Hans'],
    ['zh-Hant', 'zh-Hant'],
    ['zh-Hans-TW', 'zh-Hans'],
    ['zh-Hant-CN', 'zh-Hant'],
    ['ZH_hAnT_cn', 'zh-Hant'],
    ['zh-CN', 'zh-Hans'],
    ['zh-SG', 'zh-Hans'],
    ['zh-TW', 'zh-Hant'],
    ['zh-HK', 'zh-Hant'],
    ['zh-MO', 'zh-Hant'],
  ])('interprets %s as %s', (tag, script) => {
    expect(localeFromLanguageTag(tag)).toBe(script)
  })

  it.each(['zh', 'zh-US', 'zh-Latn-TW', 'zh-x-Hant', 'zh--CN'])(
    'does not infer a supported script from %s',
    (tag) => {
      expect(localeFromLanguageTag(tag)).toBeUndefined()
    }
  )
})
