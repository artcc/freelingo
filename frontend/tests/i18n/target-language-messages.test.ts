import { describe, expect, it } from 'vitest'
import { NATIVE_LANGUAGES, SUPPORTED_LOCALES } from '@/lib/locales'
import { TARGET_LANGUAGE_CATALOG } from '@/lib/target-languages'

it.each(['el', 'sk', 'sl', 'bg', 'et'])('keeps %s study-only', (iso) => {
  expect(SUPPORTED_LOCALES).not.toContain(iso)
  expect(NATIVE_LANGUAGES).not.toContain(iso)
  expect(TARGET_LANGUAGE_CATALOG.some((lang) => lang.iso639 === iso)).toBe(true)
})

describe.each(SUPPORTED_LOCALES)('target language messages in %s', (locale) => {
  it('provides regional labels, descriptions, greetings, and language FAQ placeholders', async () => {
    const messages = (await import(`../../../messages/${locale}.json`)).default
    for (const language of TARGET_LANGUAGE_CATALOG) {
      expect(messages.targetLanguages[language.code]?.trim()).toBeTruthy()
      expect(messages.targetLanguages[language.iso639]?.trim()).toBeTruthy()
      expect(
        messages.targetLanguages[`${language.code}-description`]?.trim()
      ).toBeTruthy()
      expect(
        messages.landing.languageGreetings[language.code]?.trim()
      ).toBeTruthy()
    }
    expect(messages.targetLanguages['pt-BR']).not.toBe(
      messages.targetLanguages['pt-PT']
    )
    expect(messages.landing.languageGreetings['pt-BR']).toBe('Oi!')
    expect(messages.landing.languageGreetings['nl-NL']).toBe('Hallo!')
    expect(messages.landing.languageGreetings['ru-RU']).toBe('Привет!')
    expect(messages.landing.languageGreetings['sv-SE']).toBe('Hej!')
    expect(messages.landing.languageGreetings['da-DK']).toBe('Hej!')
    expect(messages.landing.languageGreetings['cs-CZ']).toBe('Ahoj!')
    expect(messages.landing.languageGreetings['hr-HR']).toBe('Bok!')
    expect(messages.landing.languageGreetings['fi-FI']).toBe('Hei!')
    expect(messages.landing.languageGreetings['ro-RO']).toBe('Bună!')
    expect(messages.landing.languageGreetings['el-GR']).toBe('Γεια σου!')
    expect(messages.landing.languageGreetings['sk-SK']).toBe('Ahoj!')
    expect(messages.landing.languageGreetings['sl-SI']).toBe('Živjo!')
    expect(messages.landing.languageGreetings['bg-BG']).toBe('Здравей!')
    expect(messages.landing.languageGreetings['et-EE']).toBe('Tere!')
    expect(messages.faq.a_language).toContain('{languages}')
    expect(messages.landing.faq.languages.answer).toContain('{languages}')
    expect(messages.targetLanguages.nl?.trim()).toBeTruthy()
  })
})
