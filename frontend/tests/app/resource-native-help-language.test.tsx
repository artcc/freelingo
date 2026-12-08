import { Suspense } from 'react'
import { act, fireEvent, render, screen } from '@testing-library/react'
import { NextIntlClientProvider } from 'next-intl'
import { afterEach, describe, expect, it, vi } from 'vitest'
import messages from '../../../messages/es.json'
import GrammarDetailPage from '@/app/(app)/grammar/[slug]/page'
import PhrasebookPage from '@/app/(app)/phrasebook/page'
import VocabularySetPage from '@/app/(app)/vocabulary/[setId]/page'
import { getLanguageByCode } from '@/lib/target-languages'
import { useAuthStore, type User } from '@/store/auth'
import { useLanguageStore } from '@/store/language'

const { api } = vi.hoisted(() => ({ api: vi.fn() }))
vi.mock('@/lib/api', () => ({ apiFetch: api }))

const summaries: Record<string, string> = {
  cs: 'Naučte se běžné pozdravy.',
  'zh-Hant': '學習日常問候。',
  ja: '日常の挨拶を学びましょう。',
  ko: '일상에서 쓰는 인사말을 배워 보세요.',
}
const glossary = { term: 'greeting', meaning: '问候语', note: '这是名词。' }
const shared = {
  summary: '学习日常问候。',
  common_traps: [{ mistake: '混淆正式与非正式用语。', fix: '注意场合。' }],
  mini_glossary: [glossary],
}

afterEach(() => vi.unstubAllGlobals())

describe.each([
  {
    name: 'Grammar',
    page: () => (
      <GrammarDetailPage params={Promise.resolve({ slug: 'hello' })} />
    ),
    catalog: {
      topics: [
        {
          slug: 'hello',
          title: 'Greetings',
          level: 'A1',
          category: 'Basics',
          summary: '',
          explanation: '',
          rules: [],
          examples: [],
          common_mistakes: [],
          related: [],
        },
      ],
    },
    help: {
      ...shared,
      explanation: '先用问候语开始对话。',
      key_points: ['开头要大写。'],
      examples: [{ sentence: 'Good morning!', note: '在早上使用。' }],
    },
    native: ['先用问候语开始对话。', '开头要大写。', '在早上使用。'],
    target: 'Good morning!',
  },
  {
    name: 'Vocabulary',
    page: () => (
      <VocabularySetPage params={Promise.resolve({ setId: 'hello' })} />
    ),
    catalog: {
      set: {
        id: 'hello',
        topic: 'Greetings',
        level: 'A1',
        unit_ref: '1',
        words: [],
      },
    },
    help: {
      ...shared,
      study_tips: ['把单词写下来。'],
      word_notes: [
        { word: 'hello', meaning: '你好', note: '与人见面时使用。' },
      ],
      practice_prompts: ['试着打个招呼。'],
    },
    native: ['把单词写下来。', '你好', '与人见面时使用。', '试着打个招呼。'],
    target: 'hello',
  },
  {
    name: 'Phrasebook',
    page: () => <PhrasebookPage />,
    catalog: {
      categories: [
        {
          id: 'hello',
          situation: 'Greetings',
          level: 'A1',
          icon: '',
          phrases: [
            { text: 'Good evening!', context: '', register: 'neutral' },
          ],
        },
      ],
    },
    help: {
      ...shared,
      usage_tips: ['注意时间。'],
      register_notes: ['正式场合也适用。'],
      phrase_notes: [{ phrase: 'Good evening!', note: '在晚上使用。' }],
    },
    native: ['注意时间。', '正式场合也适用。', '在晚上使用。'],
    target: 'Good evening!',
  },
])(
  '$name native help language',
  ({ name, page, catalog, help, native, target }) => {
    async function showHelp(
      responseLanguage: string | undefined,
      nativeLanguage = 'zh-Hans',
      firstRequestFails = false
    ) {
      const helpRequest = vi.fn(() =>
        Response.json({
          native_language: responseLanguage,
          native_help: {
            ...help,
            summary: summaries[responseLanguage ?? ''] ?? help.summary,
          },
        })
      )
      if (firstRequestFails) {
        helpRequest.mockImplementationOnce(
          () => new Response(null, { status: 503 })
        )
      }
      useAuthStore.setState({
        user: { id: 1, native_language: nativeLanguage } as User,
      })
      useLanguageStore.setState({
        activeLanguage: getLanguageByCode('en-GB')!,
        needsRefresh: false,
        isSwitching: false,
      })
      api.mockImplementation(async (url: string) => {
        if (url === '/api/study-plan/current') return Response.json(null)
        if (url.includes('/native-help?')) return helpRequest()
        return Response.json(catalog)
      })
      await act(async () => {
        render(
          <NextIntlClientProvider
            locale="es"
            messages={messages}
            timeZone="UTC"
          >
            <div lang="es">
              <Suspense>{page()}</Suspense>
            </div>
          </NextIntlClientProvider>
        )
      })
      if (name === 'Vocabulary')
        fireEvent.click(
          await screen.findByRole('button', { name: /^Ayuda en/ })
        )
      if (name !== 'Grammar')
        fireEvent.click(
          await screen.findByRole('button', { name: /^Mostrar ayuda en/ })
        )
      return helpRequest
    }

    it('marks only confirmed native help as zh-Hans within a Spanish UI', async () => {
      await showHelp('zh-Hans')
      await screen.findByText(shared.summary)
      for (const text of [
        shared.summary,
        shared.common_traps[0].mistake,
        shared.common_traps[0].fix,
        glossary.meaning,
        glossary.note,
        ...native,
      ]) {
        const element = screen.getByText(text)
        expect(element.closest('[lang]')).toHaveAttribute('lang', 'zh-Hans')
        expect(element.closest('[dir]')).toHaveAttribute('dir', 'auto')
      }
      for (const text of [glossary.term, target]) {
        for (const element of screen.getAllByText(text)) {
          expect(element.closest('[lang]')).toHaveAttribute('lang', 'en-GB')
        }
      }
      expect(
        screen.getByText('Mini glosario').closest('[lang]')
      ).toHaveAttribute('lang', 'es')
    })

    it.each(['zh-Hant', 'ja', 'ko', 'cs'])(
      'marks confirmed %s native help without relabelling study examples',
      async (language) => {
        await showHelp(language, language)
        const summary = await screen.findByText(summaries[language])
        expect(summary.closest('[lang]')).toHaveAttribute('lang', language)
        for (const example of screen.getAllByText(target)) {
          expect(example.closest('[lang]')).toHaveAttribute('lang', 'en-GB')
        }
      }
    )

    it('retries a generation failure without reloading the page', async () => {
      const reload = vi.fn()
      vi.stubGlobal('location', { ...window.location, reload })
      const helpRequest = await showHelp('zh-Hans', 'zh-Hans', true)
      fireEvent.click(
        await screen.findByRole('button', { name: messages.common.retry })
      )
      await screen.findByText(shared.summary)
      expect(helpRequest).toHaveBeenCalledTimes(2)
      expect(reload).not.toHaveBeenCalled()
    })

    it.each([
      ['zh-Hans', 'zh-Hant'],
      ['fr', 'zh-Hant'],
      [undefined, 'zh-Hant'],
      ['ko-KR', 'ko'],
      ['cs-CZ', 'cs'],
    ] as const)(
      'rejects response language %s for native %s and offers manual recovery',
      async (responseLanguage, nativeLanguage) => {
        const reload = vi.fn()
        vi.stubGlobal('location', { ...window.location, reload })
        const helpRequest = await showHelp(responseLanguage, nativeLanguage)
        const reloadPage = await screen.findByRole('button', {
          name: messages.common.nativeHelpReload,
        })
        expect(screen.queryByText(shared.summary)).not.toBeInTheDocument()
        expect(screen.queryByText(/^Preparando ayuda/)).not.toBeInTheDocument()
        expect(helpRequest).toHaveBeenCalledTimes(1)
        expect(reload).not.toHaveBeenCalled()
        fireEvent.click(reloadPage)
        expect(reload).toHaveBeenCalledTimes(1)
        expect(helpRequest).toHaveBeenCalledTimes(1)
      }
    )
  }
)
