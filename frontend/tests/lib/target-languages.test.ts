import { describe, it, expect } from 'vitest'
import {
  SUPPORTED_TARGET_LANGUAGES,
  TARGET_LANGUAGE_CATALOG,
  getLanguageByCode,
  DEFAULT_TARGET_LANGUAGE,
  TARGET_LANGUAGE_CAPABILITIES,
  getTargetLanguageCapability,
  getTargetLanguageTextClass,
} from '@/lib/target-languages'

describe('SUPPORTED_TARGET_LANGUAGES', () => {
  it('includes the full catalog in order', () => {
    expect(SUPPORTED_TARGET_LANGUAGES).toEqual(TARGET_LANGUAGE_CATALOG)
  })

  it.each(SUPPORTED_TARGET_LANGUAGES)(
    '$code has all required fields and explicit capabilities',
    (lang) => {
      expect(lang.name).toBeTypeOf('string')
      expect(lang.nameEn).toBeTypeOf('string')
      expect(lang.iso639).toBe(lang.code.split('-')[0])
      expect(TARGET_LANGUAGE_CAPABILITIES[lang.code]).toBeDefined()
      expect(lang).toMatchObject(TARGET_LANGUAGE_CAPABILITIES[lang.code])
    }
  )

  it('every code is unique', () => {
    const codes = SUPPORTED_TARGET_LANGUAGES.map((l) => l.code)
    expect(new Set(codes).size).toBe(codes.length)
  })
})

describe('TARGET_LANGUAGE_CATALOG', () => {
  it('contains exactly the expected languages and flags in catalog order', () => {
    expect(
      TARGET_LANGUAGE_CATALOG.map(({ code, flagPath }) => [code, flagPath])
    ).toEqual([
      ['en-US', '/flags/usa.jpg'],
      ['en-GB', '/flags/uk.jpg'],
      ['es-ES', '/flags/spain.jpg'],
      ['it-IT', '/flags/italy.jpg'],
      ['pt-BR', '/flags/brazil.jpg'],
      ['pt-PT', '/flags/portugal.jpg'],
      ['fr-FR', '/flags/france.jpg'],
      ['de-DE', '/flags/germany.jpg'],
      ['pl-PL', '/flags/poland.jpg'],
      ['nl-NL', '/flags/netherlands.jpg'],
      ['ru-RU', '/flags/russia.jpg'],
      ['sv-SE', '/flags/sweden.jpg'],
      ['da-DK', '/flags/denmark.jpg'],
      ['cs-CZ', '/flags/czech_republic.jpg'],
      ['hr-HR', '/flags/croatia.jpg'],
      ['fi-FI', '/flags/finland.jpg'],
      ['ro-RO', '/flags/romania.jpg'],
      ['el-GR', '/flags/greece.jpg'],
      ['sk-SK', '/flags/slovakia.jpg'],
      ['sl-SI', '/flags/slovenia.jpg'],
      ['bg-BG', '/flags/bulgaria.jpg'],
      ['et-EE', '/flags/estonia.jpg'],
      ['ja-JP', '/flags/japan.jpg'],
      ['ko-KR', '/flags/south_korea.jpg'],
      ['zh-CN', '/flags/china.jpg'],
    ])
  })

  it.each(['el-GR', 'EL-gr', 'el-gr'])(
    'resolves Modern Greek for %s',
    (code) => {
      expect(getLanguageByCode(code)).toMatchObject({
        code: 'el-GR',
        name: 'Ελληνικά',
        nameEn: 'Modern Greek (Greece)',
        flagPath: '/flags/greece.jpg',
        iso639: 'el',
        script: 'greek',
        fontClass: 'font-target-greek',
        usesWordSpacing: true,
      })
      expect(getTargetLanguageCapability(code).romanization).toBeUndefined()
      expect(getTargetLanguageTextClass(code)).toContain('leading-relaxed')
    }
  )

  describe.each([
    {
      code: 'sk-SK',
      name: 'Slovenčina',
      nameEn: 'Slovak (Slovakia)',
      flagPath: '/flags/slovakia.jpg',
      iso639: 'sk',
      script: 'latin',
      fontClass: 'font-target-latin',
    },
    {
      code: 'sl-SI',
      name: 'Slovenščina',
      nameEn: 'Slovenian (Slovenia)',
      flagPath: '/flags/slovenia.jpg',
      iso639: 'sl',
      script: 'latin',
      fontClass: 'font-target-latin',
    },
    {
      code: 'bg-BG',
      name: 'Български',
      nameEn: 'Bulgarian (Bulgaria)',
      flagPath: '/flags/bulgaria.jpg',
      iso639: 'bg',
      script: 'cyrillic',
      fontClass: 'font-target-cyrillic',
    },
    {
      code: 'et-EE',
      name: 'Eesti',
      nameEn: 'Estonian (Estonia)',
      flagPath: '/flags/estonia.jpg',
      iso639: 'et',
      script: 'latin',
      fontClass: 'font-target-latin',
    },
  ])('$nameEn', (language) => {
    const { code, iso639 } = language
    const [, region] = code.split('-')
    const mixedCase = `${iso639.toUpperCase()}-${region.toLowerCase()}`

    it.each([code, mixedCase, code.toLowerCase()])(
      'resolves canonical metadata and typography for %s',
      (input) => {
        expect(getLanguageByCode(input)).toEqual({
          ...language,
          usesWordSpacing: true,
        })
        expect(getTargetLanguageCapability(input).romanization).toBeUndefined()
        expect(getTargetLanguageTextClass(input)).toContain(language.fontClass)
        expect(getTargetLanguageTextClass(input)).toContain('leading-relaxed')
      }
    )

    it('requires the regional code', () => {
      expect(getLanguageByCode(iso639)).toBeUndefined()
    })
  })

  it('keeps canonical Brazilian metadata distinct from Portugal', () => {
    expect(getLanguageByCode('PT-br')).toMatchObject({
      code: 'pt-BR',
      name: 'Português (Brasil)',
      nameEn: 'Portuguese (Brazil)',
      flagPath: '/flags/brazil.jpg',
      iso639: 'pt',
      fontClass: 'font-target-latin',
      script: 'latin',
      usesWordSpacing: true,
    })
    expect(getTargetLanguageTextClass('pt-BR')).toBe(
      getTargetLanguageTextClass('pt-PT')
    )
  })

  it('resolves canonical Dutch metadata and Latin typography', () => {
    expect(getLanguageByCode('NL-nl')).toMatchObject({
      code: 'nl-NL',
      name: 'Nederlands',
      nameEn: 'Dutch (Netherlands)',
      flagPath: '/flags/netherlands.jpg',
      iso639: 'nl',
      fontClass: 'font-target-latin',
      script: 'latin',
      usesWordSpacing: true,
    })
    expect(getTargetLanguageTextClass('nl-NL')).toContain('font-target-latin')
    expect(getTargetLanguageTextClass('nl-NL')).toContain('leading-relaxed')
  })

  it('resolves canonical Russian metadata without mandatory romanization', () => {
    expect(getLanguageByCode('RU-ru')).toMatchObject({
      code: 'ru-RU',
      name: 'Русский',
      nameEn: 'Russian',
      flagPath: '/flags/russia.jpg',
      iso639: 'ru',
      fontClass: 'font-target-cyrillic',
      script: 'cyrillic',
      usesWordSpacing: true,
    })
    expect(getLanguageByCode('ru-RU')?.romanization).toBeUndefined()
  })

  it.each(['sv-SE', 'SV-se', 'sv-se'])(
    'resolves Swedish metadata for %s',
    (code) => {
      expect(getLanguageByCode(code)).toEqual({
        code: 'sv-SE',
        name: 'Svenska',
        nameEn: 'Swedish',
        flagPath: '/flags/sweden.jpg',
        iso639: 'sv',
        script: 'latin',
        fontClass: 'font-target-latin',
        usesWordSpacing: true,
      })
      expect(getTargetLanguageTextClass(code)).toContain('font-target-latin')
      expect(getTargetLanguageTextClass(code)).toContain('leading-relaxed')
      expect(getLanguageByCode('sv')).toBeUndefined()
    }
  )

  it.each(['da-DK', 'DA-dk', 'da-dk'])(
    'resolves Danish metadata and Latin typography for %s',
    (code) => {
      expect(getLanguageByCode(code)).toEqual({
        code: 'da-DK',
        name: 'Dansk',
        nameEn: 'Danish',
        flagPath: '/flags/denmark.jpg',
        iso639: 'da',
        script: 'latin',
        fontClass: 'font-target-latin',
        usesWordSpacing: true,
      })
      expect(TARGET_LANGUAGE_CAPABILITIES['da-DK']).toEqual({
        script: 'latin',
        fontClass: 'font-target-latin',
        usesWordSpacing: true,
      })
      expect(getTargetLanguageTextClass(code)).toContain('font-target-latin')
      expect(getTargetLanguageTextClass(code)).toContain('leading-relaxed')
      expect(getLanguageByCode('da')).toBeUndefined()
    }
  )

  it.each(['cs-CZ', 'CS-cz', 'cs-cz'])(
    'resolves Czech metadata and Latin typography for %s',
    (code) => {
      expect(getLanguageByCode(code)).toEqual({
        code: 'cs-CZ',
        name: 'Čeština',
        nameEn: 'Czech',
        flagPath: '/flags/czech_republic.jpg',
        iso639: 'cs',
        script: 'latin',
        fontClass: 'font-target-latin',
        usesWordSpacing: true,
      })
      expect(TARGET_LANGUAGE_CAPABILITIES['cs-CZ']).toEqual({
        script: 'latin',
        fontClass: 'font-target-latin',
        usesWordSpacing: true,
      })
      expect(getTargetLanguageCapability(code)).toEqual(
        TARGET_LANGUAGE_CAPABILITIES['cs-CZ']
      )
      expect(getTargetLanguageTextClass(code)).toContain('font-target-latin')
      expect(getTargetLanguageTextClass(code)).toContain('leading-relaxed')
      expect(getLanguageByCode('cs')).toBeUndefined()
    }
  )

  it.each(['hr-HR', 'HR-hr', 'hr-hr'])(
    'resolves Croatian metadata and Latin typography for %s',
    (code) => {
      expect(getLanguageByCode(code)).toEqual({
        code: 'hr-HR',
        name: 'Hrvatski',
        nameEn: 'Croatian',
        flagPath: '/flags/croatia.jpg',
        iso639: 'hr',
        script: 'latin',
        fontClass: 'font-target-latin',
        usesWordSpacing: true,
      })
      expect(TARGET_LANGUAGE_CAPABILITIES['hr-HR']).toEqual({
        script: 'latin',
        fontClass: 'font-target-latin',
        usesWordSpacing: true,
      })
      expect(getTargetLanguageCapability(code)).toEqual(
        TARGET_LANGUAGE_CAPABILITIES['hr-HR']
      )
      expect(getTargetLanguageTextClass(code)).toContain('font-target-latin')
      expect(getTargetLanguageTextClass(code)).toContain('leading-relaxed')
      expect(getLanguageByCode(code)?.romanization).toBeUndefined()
      expect(getLanguageByCode('hr')).toBeUndefined()
    }
  )

  it.each(['fi-FI', 'FI-fi', 'fi-fi'])(
    'resolves Finnish metadata and Latin typography for %s',
    (code) => {
      expect(getLanguageByCode(code)).toEqual({
        code: 'fi-FI',
        name: 'Suomi',
        nameEn: 'Finnish',
        flagPath: '/flags/finland.jpg',
        iso639: 'fi',
        script: 'latin',
        fontClass: 'font-target-latin',
        usesWordSpacing: true,
      })
      expect(TARGET_LANGUAGE_CAPABILITIES['fi-FI']).toEqual({
        script: 'latin',
        fontClass: 'font-target-latin',
        usesWordSpacing: true,
      })
      expect(getTargetLanguageCapability(code)).toEqual(
        TARGET_LANGUAGE_CAPABILITIES['fi-FI']
      )
      expect(getTargetLanguageTextClass(code)).toContain('font-target-latin')
      expect(getTargetLanguageTextClass(code)).toContain('leading-relaxed')
      expect(getLanguageByCode(code)?.romanization).toBeUndefined()
      expect(getLanguageByCode('fi')).toBeUndefined()
    }
  )

  it.each(['ro-RO', 'RO-ro', 'ro-ro'])(
    'resolves Romanian metadata and Latin typography for %s',
    (code) => {
      expect(getLanguageByCode(code)).toEqual({
        code: 'ro-RO',
        name: 'Română',
        nameEn: 'Romanian (Romania)',
        flagPath: '/flags/romania.jpg',
        iso639: 'ro',
        script: 'latin',
        fontClass: 'font-target-latin',
        usesWordSpacing: true,
      })
      expect(TARGET_LANGUAGE_CAPABILITIES['ro-RO']).toEqual({
        script: 'latin',
        fontClass: 'font-target-latin',
        usesWordSpacing: true,
      })
      expect(getTargetLanguageCapability(code)).toEqual(
        TARGET_LANGUAGE_CAPABILITIES['ro-RO']
      )
      expect(getTargetLanguageTextClass(code)).toContain('font-target-latin')
      expect(getTargetLanguageTextClass(code)).toContain('leading-relaxed')
      expect(getLanguageByCode(code)?.romanization).toBeUndefined()
      expect(getLanguageByCode('ro')).toBeUndefined()
    }
  )

  it('contains complete Polish display metadata', () => {
    expect(getLanguageByCode('pl-PL')).toMatchObject({
      name: 'Polski',
      nameEn: 'Polish',
      flagPath: '/flags/poland.jpg',
      iso639: 'pl',
      fontClass: 'font-target-latin',
      script: 'latin',
      usesWordSpacing: true,
    })
  })

  it('contains complete CJK display metadata', () => {
    expect(getLanguageByCode('ja-JP')).toMatchObject({
      name: '日本語',
      nameEn: 'Japanese',
      flagPath: '/flags/japan.jpg',
      iso639: 'ja',
      fontClass: 'font-target-ja',
    })
    expect(getLanguageByCode('ko-KR')).toMatchObject({
      name: '한국어',
      nameEn: 'Korean',
      flagPath: '/flags/south_korea.jpg',
      iso639: 'ko',
      fontClass: 'font-target-ko',
    })
    expect(getLanguageByCode('zh-CN')).toMatchObject({
      name: '中文（中国）',
      nameEn: 'Chinese (Mainland China)',
      flagPath: '/flags/china.jpg',
      iso639: 'zh',
      fontClass: 'font-target-zh',
    })
  })
})

describe('getLanguageByCode', () => {
  it('returns the correct language for a valid code', () => {
    const lang = getLanguageByCode('es-ES')
    expect(lang).toBeDefined()
    expect(lang!.code).toBe('es-ES')
    expect(lang!.name).toBe('Español')
    expect(lang!.nameEn).toBe('Spanish')
    expect(lang!.iso639).toBe('es')
  })

  it('returns English (UK) for en-GB', () => {
    const lang = getLanguageByCode('en-GB')
    expect(lang).toBeDefined()
    expect(lang!.name).toBe('English (UK)')
  })

  it('returns English (US) for en-US', () => {
    const lang = getLanguageByCode('en-US')
    expect(lang).toBeDefined()
    expect(lang!.name).toBe('English (US)')
  })

  it('returns Italian for it-IT', () => {
    const lang = getLanguageByCode('it-IT')
    expect(lang).toBeDefined()
    expect(lang!.name).toBe('Italiano')
  })

  it('returns Polish for pl-PL', () => {
    const lang = getLanguageByCode('pl-PL')
    expect(lang).toBeDefined()
    expect(lang!.code).toBe('pl-PL')
    expect(lang!.name).toBe('Polski')
    expect(lang!.nameEn).toBe('Polish')
    expect(lang!.iso639).toBe('pl')
  })

  it('returns Portuguese for pt-PT', () => {
    const lang = getLanguageByCode('pt-PT')
    expect(lang).toBeDefined()
    expect(lang!.name).toBe('Português (Portugal)')
  })

  it('returns French for fr-FR', () => {
    const lang = getLanguageByCode('fr-FR')
    expect(lang).toBeDefined()
    expect(lang!.code).toBe('fr-FR')
    expect(lang!.name).toBe('Français')
    expect(lang!.nameEn).toBe('French')
    expect(lang!.iso639).toBe('fr')
  })

  it('returns German for de-DE', () => {
    const lang = getLanguageByCode('de-DE')
    expect(lang).toBeDefined()
    expect(lang!.code).toBe('de-DE')
    expect(lang!.name).toBe('Deutsch')
    expect(lang!.nameEn).toBe('German')
    expect(lang!.iso639).toBe('de')
  })

  it('returns undefined for an unknown code', () => {
    expect(getLanguageByCode('')).toBeUndefined()
  })

  it('matches codes case-insensitively', () => {
    expect(getLanguageByCode('ES-ES')?.code).toBe('es-ES')
    expect(getLanguageByCode('es-es')?.code).toBe('es-ES')
    expect(getLanguageByCode('EN-US')?.code).toBe('en-US')
  })
})

describe('DEFAULT_TARGET_LANGUAGE', () => {
  it('is en-GB', () => {
    expect(DEFAULT_TARGET_LANGUAGE).toBe('en-GB')
  })

  it('is present in SUPPORTED_TARGET_LANGUAGES', () => {
    const lang = getLanguageByCode(DEFAULT_TARGET_LANGUAGE)
    expect(lang).toBeDefined()
  })
})

describe('TargetLanguage interface compliance', () => {
  it('all languages have non-empty nameEn', () => {
    SUPPORTED_TARGET_LANGUAGES.forEach((lang) => {
      expect(lang.nameEn.length).toBeGreaterThan(0)
    })
  })

  it('all languages have non-empty name', () => {
    SUPPORTED_TARGET_LANGUAGES.forEach((lang) => {
      expect(lang.name.length).toBeGreaterThan(0)
    })
  })
})

describe('target language capabilities', () => {
  it.each(['ru-RU', 'RU-ru', 'ru-ru', 'bg-BG', 'BG-bg', 'bg-bg'])(
    'keeps Cyrillic typography and word spacing for %s',
    (code) => {
      expect(getTargetLanguageCapability(code)).toEqual({
        script: 'cyrillic',
        fontClass: 'font-target-cyrillic',
        usesWordSpacing: true,
      })
      expect(getTargetLanguageTextClass(code)).toContain('font-target-cyrillic')
      expect(getTargetLanguageTextClass(code)).toContain('text-base')
      expect(getTargetLanguageTextClass(code)).toContain('leading-relaxed')
      expect(getTargetLanguageTextClass(code)).toContain('tracking-normal')
    }
  )

  it('keeps CJK capabilities enabled in the supported catalog', () => {
    expect(TARGET_LANGUAGE_CAPABILITIES['ja-JP']).toMatchObject({
      script: 'hiragana-katakana-kanji',
      fontClass: 'font-target-ja',
      usesWordSpacing: false,
      romanization: 'romaji',
    })
    expect(TARGET_LANGUAGE_CAPABILITIES['ko-KR']).toMatchObject({
      script: 'hangul',
      fontClass: 'font-target-ko',
      usesWordSpacing: true,
      romanization: 'revised-romanization',
    })
    expect(TARGET_LANGUAGE_CAPABILITIES['zh-CN']).toMatchObject({
      script: 'simplified-hanzi',
      fontClass: 'font-target-zh',
      usesWordSpacing: false,
      romanization: 'pinyin',
    })
    expect(TARGET_LANGUAGE_CAPABILITIES['pl-PL']).toMatchObject({
      script: 'latin',
      fontClass: 'font-target-latin',
      usesWordSpacing: true,
    })
  })

  it('returns safe Latin defaults for unknown codes', () => {
    expect(getTargetLanguageCapability('xx-XX')).toMatchObject({
      script: 'latin',
      fontClass: 'font-target-latin',
      usesWordSpacing: true,
    })
  })

  it('uses CJK-friendly text classes for future CJK languages', () => {
    expect(getTargetLanguageTextClass('zh-CN')).toContain('font-target-zh')
    expect(getTargetLanguageTextClass('zh-CN')).toContain('leading-loose')
    expect(getTargetLanguageTextClass('zh-CN')).not.toContain('font-mono')
    expect(getTargetLanguageTextClass('en-GB')).toContain('font-target-latin')
    expect(getTargetLanguageTextClass('pl-PL')).toContain('font-target-latin')
    expect(getTargetLanguageTextClass('pl-PL')).toContain('leading-relaxed')
  })
})
