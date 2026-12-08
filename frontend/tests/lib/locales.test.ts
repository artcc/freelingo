import { describe, expect, it } from 'vitest'
import { localeFromLanguageTag } from '@/lib/locales'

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
