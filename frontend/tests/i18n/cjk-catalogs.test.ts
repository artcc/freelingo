import {
  parse,
  TYPE,
  type MessageFormatElement,
} from '@formatjs/icu-messageformat-parser'
import { createTranslator } from 'next-intl'
import { describe, expect, it } from 'vitest'
import { NATIVE_LANGUAGES, SUPPORTED_LOCALES } from '@/lib/locales'
import en from '../../../messages/en.json'
import ja from '../../../messages/ja.json'
import ko from '../../../messages/ko.json'
import zhHans from '../../../messages/zh-Hans.json'
import zhHant from '../../../messages/zh-Hant.json'

function* messagePairs(
  source: unknown,
  translation: unknown,
  path = ''
): Generator<[string, string, string]> {
  if (typeof source === 'string' && typeof translation === 'string') {
    yield [path, source, translation]
    return
  }
  if (
    !source ||
    typeof source !== 'object' ||
    !translation ||
    typeof translation !== 'object'
  ) {
    throw new Error(`Unexpected catalog value at ${path}`)
  }
  expect(Array.isArray(translation), path).toBe(Array.isArray(source))
  expect(Object.keys(translation).sort(), path).toEqual(
    Object.keys(source).sort()
  )
  for (const [key, value] of Object.entries(source)) {
    yield* messagePairs(
      value,
      (translation as Record<string, unknown>)[key],
      path ? `${path}.${key}` : key
    )
  }
}

function messageContract(message: string) {
  const args = new Set<string>()
  const tags = new Set<string>()
  function visit(elements: MessageFormatElement[]) {
    for (const element of elements) {
      if (element.type === TYPE.literal || element.type === TYPE.pound) continue
      if (element.type === TYPE.tag) {
        tags.add(element.value)
        visit(element.children)
      } else {
        args.add(element.value)
        if (element.type === TYPE.plural || element.type === TYPE.select) {
          for (const option of Object.values(element.options))
            visit(option.value)
        }
      }
    }
  }
  visit(parse(message))
  return { args: [...args].sort(), tags: [...tags].sort() }
}

describe.each([
  { locale: 'ja', messages: ja },
  { locale: 'ko', messages: ko },
  { locale: 'zh-Hans', messages: zhHans },
  { locale: 'zh-Hant', messages: zhHant },
])('$locale interface catalog', ({ locale, messages }) => {
  it('renders every message with matching structure, arguments and rich-text tags', () => {
    for (const [key, english, translated] of messagePairs(en, messages)) {
      const { args, tags } = messageContract(english)
      expect(messageContract(translated), key).toEqual({ args, tags })
      const t = createTranslator({
        locale,
        messages: { message: translated },
        onError: (error) => {
          throw error
        },
      })
      const markup = Object.fromEntries(
        tags.map((tag) => [tag, (text: string) => text])
      )
      for (const count of english.includes(', plural,') ? [0, 1, 21] : [2]) {
        const values = Object.fromEntries(args.map((arg) => [arg, count]))
        expect(
          t.markup('message', { ...values, ...markup }).trim(),
          key
        ).not.toBe('')
      }
    }
  })
})

describe('interface and native language labels', () => {
  it.each(SUPPORTED_LOCALES)(
    'names the selectable languages in %s',
    async (locale) => {
      const messages = (await import(`../../../messages/${locale}.json`))
        .default
      for (const code of NATIVE_LANGUAGES)
        expect(messages.languages[code]?.trim()).toBeTruthy()
      for (const code of SUPPORTED_LOCALES) {
        expect(
          messages.admin.dashboardBanner.locales[code]?.trim()
        ).toBeTruthy()
      }
    }
  )
})
