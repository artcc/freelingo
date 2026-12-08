import {
  parse,
  TYPE,
  type MessageFormatElement,
} from '@formatjs/icu-messageformat-parser'
import { createTranslator } from 'next-intl'
import { describe, expect, it } from 'vitest'
import { NATIVE_LANGUAGES, SUPPORTED_LOCALES } from '@/lib/locales'
import en from '../../../messages/en.json'
import zhHans from '../../../messages/zh-Hans.json'

function flatten(
  messages: Record<string, unknown>,
  prefix = ''
): Record<string, string> {
  const result: Record<string, string> = {}
  for (const [key, value] of Object.entries(messages)) {
    const path = `${prefix}${key}`
    if (typeof value === 'string') result[path] = value
    else
      Object.assign(
        result,
        flatten(value as Record<string, unknown>, `${path}.`)
      )
  }
  return result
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

describe('Simplified Chinese interface', () => {
  it('renders the complete catalog with the same arguments and rich-text tags', () => {
    const source = flatten(en)
    const translated = flatten(zhHans)
    expect(Object.keys(translated).sort()).toEqual(Object.keys(source).sort())
    for (const [key, english] of Object.entries(source)) {
      const chinese = translated[key]
      const { args, tags } = messageContract(english)
      expect(messageContract(chinese), key).toEqual({ args, tags })
      const t = createTranslator({
        locale: 'zh-Hans',
        messages: { message: chinese },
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
