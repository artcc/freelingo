import { act, fireEvent, render, screen, waitFor } from '@testing-library/react'
import type { ReactNode } from 'react'
import { beforeEach, describe, expect, it, vi } from 'vitest'

const mocks = vi.hoisted(() => ({
  apiFetch: vi.fn(),
}))

vi.mock('next/navigation', () => ({
  useParams: () => ({ id: '1' }),
  useRouter: () => ({ push: vi.fn(), replace: vi.fn() }),
  usePathname: () => '/lesson/1',
  useSearchParams: () => new URLSearchParams(),
}))
vi.mock('next/link', () => ({
  default: ({ children, href }: { children: ReactNode; href: string }) => (
    <a href={href}>{children}</a>
  ),
}))
vi.mock('next-intl', () => ({
  useTranslations: () =>
    Object.assign((key: string) => key, { rich: (key: string) => key }),
  useLocale: () => 'en',
}))
vi.mock('@/lib/api', () => ({ apiFetch: mocks.apiFetch }))
vi.mock('@/data/grammar', () => ({
  getGrammarTopics: () => Promise.resolve([]),
}))
vi.mock('@/components/billing/PaywallBanner', () => ({
  PaywallBanner: () => null,
}))
vi.mock('@/components/billing/FreemiumQuotaBanner', () => ({
  FreemiumQuotaBanner: () => null,
}))
vi.mock('@/components/ui/AudioPlayer', () => ({ AudioPlayer: () => null }))
vi.mock('@/components/ui/VoiceRecorder', () => ({
  VoiceRecorder: () => null,
}))
vi.mock('@/components/ui/confirm-dialog', () => ({
  ConfirmDialog: () => null,
}))
vi.mock('@/components/ui/WordTooltip', () => ({
  WordTooltip: () => null,
  useWordSave: () => ({
    selectedWord: null,
    tooltipPos: null,
    saveState: 'idle',
    handleTextSelection: vi.fn(),
    handleSaveWord: vi.fn(),
    dismissTooltip: vi.fn(),
  }),
}))
vi.mock('@/components/ui/page-loading', () => ({
  PageLoading: ({ label }: { label: string }) => <p role="status">{label}</p>,
}))
vi.mock('@/components/reviews/ReviewPrompt', () => ({
  ReviewPrompt: () => null,
  getReviewPromptDismissal: () => ({ count: 0, lastDismissedAt: null }),
}))

import LessonPage from '@/app/(app)/lesson/[id]/page'
import { getLanguageByCode } from '@/lib/target-languages'
import { useAuthStore } from '@/store/auth'
import { useConfigStore } from '@/store/config'
import { useFreemiumStore } from '@/store/freemium'
import { useLanguageStore } from '@/store/language'
import { useProgressStore } from '@/store/progress'

const ANSWER = 'Ich habe viele abenteuer gehabt. Ich bin mit auto gefahren.'

const CORRECTIONS = [
  {
    original: 'abenteuer',
    corrected: 'Abenteuer',
    explanation: 'Nouns are capitalized in German.',
  },
  {
    original: 'mit auto',
    corrected: 'mit dem Auto',
    explanation: "Dative article after 'mit'.",
  },
  {
    original: 'Deutschalnd',
    corrected: 'Deutschland',
    explanation: 'Spelling of the country name.',
  },
]

function jsonResponse(data: unknown) {
  return new Response(JSON.stringify(data), {
    status: 200,
    headers: { 'Content-Type': 'application/json' },
  })
}

function lessonDetail(overrides: {
  targetLanguage?: string
  isCompleted?: boolean
  exercise?: Record<string, unknown>
}) {
  return {
    target_language: overrides.targetLanguage ?? 'de-DE',
    lesson: {
      id: 1,
      study_plan_id: 1,
      title: 'Meine letzte Reise',
      lesson_type: 'writing',
      cefr_level: 'A2',
      content: {},
      is_completed: overrides.isCompleted ?? false,
    },
    exercises: [
      {
        id: 10,
        exercise_type: 'free_write',
        question: 'Describe your last trip.',
        options: ['grammar'],
        correct_answer: 'Sample answer.',
        explanation: null,
        native_explanation: null,
        user_answer: null,
        score: null,
        feedback: null,
        corrections: null,
        native_hint: null,
        ...overrides.exercise,
      },
    ],
  }
}

function mockApi(
  detail: ReturnType<typeof lessonDetail>,
  answerResult?: Record<string, unknown>
) {
  mocks.apiFetch.mockImplementation((url: string) => {
    if (url === '/api/lessons/1') return Promise.resolve(jsonResponse(detail))
    if (url === '/api/lessons/exercises/10/answer') {
      return Promise.resolve(jsonResponse(answerResult ?? {}))
    }
    return Promise.resolve(new Response(null, { status: 404 }))
  })
}

async function renderLesson() {
  let result!: ReturnType<typeof render>
  // Finish the mocked load and answer-restoration effect before interacting.
  // Finding the textarea alone can observe the DOM before that effect runs.
  await act(async () => {
    result = render(<LessonPage />)
  })
  return result
}

async function submitTextAnswer(answer = ANSWER) {
  const textarea = screen.getByPlaceholderText('yourAnswer')
  fireEvent.change(textarea, { target: { value: answer } })
  expect(textarea).toHaveValue(answer)
  const submitButton = screen.getByRole('button', { name: 'submitAnswer' })
  expect(submitButton).toBeEnabled()
  fireEvent.click(submitButton)
  await waitFor(() =>
    expect(mocks.apiFetch).toHaveBeenCalledWith(
      '/api/lessons/exercises/10/answer',
      expect.objectContaining({
        method: 'POST',
        body: JSON.stringify({ answer }),
      })
    )
  )
}

function annotatedBlock(container: HTMLElement): HTMLElement {
  const del = container.querySelector('del') as HTMLElement
  return del.closest('.whitespace-pre-wrap') as HTMLElement
}

// The score badge is the labelled icon rendered next to the answer field.
function scoreBadge(label: string): HTMLElement {
  return screen.getByRole('img', { name: label })
}

describe('LessonPage exercise feedback and corrections', () => {
  beforeEach(() => {
    mocks.apiFetch.mockReset()
    useAuthStore.setState(useAuthStore.getInitialState(), true)
    useConfigStore.setState(useConfigStore.getInitialState(), true)
    useFreemiumStore.setState(useFreemiumStore.getInitialState(), true)
    useLanguageStore.setState(
      {
        ...useLanguageStore.getInitialState(),
        activeLanguage: getLanguageByCode('de-DE') ?? null,
      },
      true
    )
    useProgressStore.setState(useProgressStore.getInitialState(), true)
    useAuthStore.getState().startSession('test-session')
    useAuthStore.getState().setUser({
      id: 1,
      username: 'learner',
      displayName: 'Learner',
      native_language: 'en',
      role: 'user',
      subscription_status: 'active',
      conversation_max_duration: 300,
      conversation_inactivity_timeout: 30,
    })
  })

  it('offers voice practice when reviewing a completed lesson', async () => {
    mockApi(lessonDetail({ isCompleted: true }))
    await renderLesson()
    expect(
      await screen.findByRole('button', { name: 'action' })
    ).toBeInTheDocument()
  })

  it('does not offer lesson practice before completion', async () => {
    mockApi(lessonDetail({}))
    await renderLesson()
    await screen.findByPlaceholderText('yourAnswer')
    expect(screen.queryByRole('button', { name: 'action' })).toBeNull()
  })

  it('distinguishes stored help from the original explanation after a native-language change', async () => {
    useAuthStore.getState().setUser({
      ...useAuthStore.getState().user!,
      native_language: 'zh-Hans',
    })
    mockApi(
      lessonDetail({
        exercise: {
          user_answer: ANSWER,
          score: 1,
          explanation: 'Achte auf den Artikel.',
          native_explanation: 'Fíjate en el artículo.',
        },
      })
    )
    await renderLesson()
    const saved = await screen.findByText('Fíjate en el artículo.')
    expect(saved.parentElement).toHaveTextContent('savedHelp')
    expect(saved.parentElement).not.toHaveTextContent('zh-Hans')
    expect(screen.getByText('Achte auf den Artikel.')).toBeVisible()
  })

  it('offers practice immediately after successful lesson completion', async () => {
    const detail = lessonDetail({ exercise: { user_answer: ANSWER, score: 1 } })
    mocks.apiFetch.mockImplementation((url: string) => {
      if (url === '/api/lessons/1') return Promise.resolve(jsonResponse(detail))
      if (url === '/api/lessons/1/complete') {
        return Promise.resolve(
          jsonResponse({ ...detail.lesson, is_completed: true })
        )
      }
      return Promise.resolve(new Response(null, { status: 404 }))
    })
    await renderLesson()
    fireEvent.click(
      await screen.findByRole('button', { name: 'completeLesson' })
    )
    await screen.findByText('lessonDone')
    expect(useProgressStore.getState().completedToday).toEqual([1])
    expect(screen.getByRole('button', { name: 'action' })).toBeInTheDocument()
  })

  it('shows an informative loading state until the next lesson is prepared', async () => {
    const detail = lessonDetail({ exercise: { user_answer: ANSWER, score: 1 } })
    let todayCalls = 0
    let resolveToday!: (value: Response) => void
    mocks.apiFetch.mockImplementation((url: string) => {
      if (url === '/api/lessons/1') return Promise.resolve(jsonResponse(detail))
      if (url === '/api/lessons/1/complete') {
        return Promise.resolve(
          jsonResponse({ ...detail.lesson, is_completed: true })
        )
      }
      if (url === '/api/study-plan/today') {
        todayCalls += 1
        if (todayCalls > 1) {
          return new Promise<Response>((resolve) => {
            resolveToday = resolve
          })
        }
      }
      return Promise.resolve(new Response(null, { status: 404 }))
    })
    await renderLesson()
    fireEvent.click(
      await screen.findByRole('button', { name: 'completeLesson' })
    )

    expect(await screen.findByRole('status')).toHaveTextContent('completing')
    expect(screen.queryByText('lessonDone')).toBeNull()
    expect(todayCalls).toBe(2)

    await act(async () => {
      resolveToday(
        jsonResponse({ progress_day: 1, total_days: 2, lessons: [] })
      )
    })
    expect(await screen.findByText('lessonDone')).toBeInTheDocument()
    expect(screen.queryByRole('status')).toBeNull()
  })

  it('renders inline annotations, the corrections list and the amber state after evaluation', async () => {
    mockApi(lessonDetail({}), {
      id: 10,
      score: 0.8,
      feedback: 'Great job!',
      correct_answer: 'Sample answer.',
      corrections: CORRECTIONS,
    })
    const { container } = await renderLesson()

    await submitTextAnswer()

    await waitFor(() =>
      expect(screen.queryByPlaceholderText('yourAnswer')).toBeNull()
    )
    const block = annotatedBlock(container)
    expect(block.textContent).toBe(
      'Ich habe viele abenteuer Abenteuer gehabt. Ich bin mit auto mit dem Auto gefahren.'
    )
    expect(block.className).toContain('border-fl-warning/50')
    const inlineDeletions = Array.from(block.querySelectorAll('del')).map(
      (el) => el.textContent
    )
    const inlineInsertions = Array.from(block.querySelectorAll('ins')).map(
      (el) => el.textContent
    )
    expect(inlineDeletions).toEqual(['abenteuer', 'mit auto'])
    expect(inlineInsertions).toEqual(['Abenteuer', 'mit dem Auto'])

    expect(scoreBadge('corrections')).toHaveClass('text-fl-warning')

    // Corrections list shows every correction, including the one whose
    // fragment does not occur in the answer.
    const list = screen.getByText('corrections').closest('div') as HTMLElement
    const items = list.querySelectorAll('li')
    expect(items).toHaveLength(3)
    expect(items[2].querySelector('del')?.textContent).toBe('Deutschalnd')
    expect(items[2].querySelector('ins')?.textContent).toBe('Deutschland')
    expect(items[2].textContent).toContain('Spelling of the country name.')
    for (const item of items) {
      expect(item.querySelector('del')).toHaveClass('text-fl-error-fg')
      expect(item.querySelector('ins')).toHaveClass('text-fl-success')
      expect(item.querySelector('p')).toHaveClass('text-base')
      expect(item.querySelector('p')).not.toHaveClass('text-sm')
      expect(item.querySelector('p:last-child')).toHaveClass('text-sm')
    }
    expect(screen.getByText('Great job!')).toBeInTheDocument()
  })

  it('marks Japanese feedback and correction explanations on submission and after reopening', async () => {
    const user = useAuthStore.getState().user!
    useAuthStore.getState().setUser({ ...user, native_language: 'ja' })
    const answer = 'I goed to London.'
    const correction = {
      original: 'goed',
      corrected: 'went',
      explanation: '過去形を使いましょう。',
    }
    const evaluation = {
      score: 0.8,
      feedback: 'よくできました。',
      feedback_language: 'ja',
      corrections: [correction],
    }
    const checkLanguages = async () => {
      for (const text of [evaluation.feedback, correction.explanation]) {
        const paragraph = await screen.findByText(text)
        expect(paragraph).toHaveAttribute('lang', 'ja')
        expect(paragraph).toHaveAttribute('dir', 'auto')
      }
      expect(screen.getByText('Describe your last trip.')).toHaveAttribute(
        'lang',
        'en-GB'
      )
      for (const occurrences of [
        screen.getAllByText(correction.original, { selector: 'del' }),
        screen.getAllByText(correction.corrected, { selector: 'ins' }),
      ]) {
        // The annotated answer and the separate corrections list both show the pair.
        expect(occurrences).toHaveLength(2)
        for (const occurrence of occurrences) {
          expect(occurrence.closest('[lang]')).toHaveAttribute('lang', 'en-GB')
        }
      }
    }

    mockApi(lessonDetail({ targetLanguage: 'en-GB' }), evaluation)
    const view = await renderLesson()
    await submitTextAnswer(answer)
    await checkLanguages()
    view.unmount()

    useAuthStore.getState().setUser({ ...user, native_language: 'ko' })
    mockApi(
      lessonDetail({
        targetLanguage: 'en-GB',
        isCompleted: true,
        exercise: { ...evaluation, user_answer: answer },
      })
    )
    await renderLesson()
    await checkLanguages()
  })

  it('marks only the quoted answer in the plan language on submission and review', async () => {
    const exercise = {
      exercise_type: 'fill_blank',
      question: '___ name is Maria.',
      correct_answer: 'Her',
      options: null,
    }
    const result = {
      score: 0,
      correct_answer: exercise.correct_answer,
      feedback: '正解は「Her」です。',
      feedback_language: 'ja',
      feedback_answer_parts: { before: '正解は「', after: '」です。' },
    }
    const checkFeedback = async () => {
      const answer = await screen.findByText('Her', {
        selector: 'p[lang="ja"] > span',
      })
      expect(answer).toHaveAttribute('lang', 'en-GB')
      expect(answer.parentElement?.textContent).toBe(result.feedback)
      expect(answer.parentElement?.children).toHaveLength(1)
    }

    mockApi(lessonDetail({ targetLanguage: 'en-GB', exercise }), result)
    const view = await renderLesson()
    await submitTextAnswer('His')
    await checkFeedback()
    view.unmount()

    mockApi(
      lessonDetail({
        isCompleted: true,
        targetLanguage: 'en-GB',
        exercise: { ...exercise, ...result, user_answer: 'His' },
      })
    )
    await renderLesson()
    await checkFeedback()
  })

  it('renders persisted corrections with unknown language for legacy feedback', async () => {
    mockApi(
      lessonDetail({
        isCompleted: true,
        exercise: {
          user_answer: ANSWER,
          score: 0.8,
          feedback: 'The correct answer is: Sample answer.',
          feedback_language: null,
          corrections: CORRECTIONS,
        },
      })
    )
    const { container } = await renderLesson()

    await screen.findByText('corrections')
    for (const text of [
      'The correct answer is: Sample answer.',
      CORRECTIONS[0].explanation,
    ]) {
      const paragraph = screen.getByText(text)
      expect(paragraph).toHaveAttribute('lang', '')
      expect(paragraph).toHaveAttribute('dir', 'auto')
      expect(paragraph.children).toHaveLength(0)
    }

    expect(screen.queryByPlaceholderText('yourAnswer')).toBeNull()
    const block = annotatedBlock(container)
    expect(block.className).toContain('border-fl-warning/50')
    expect(
      Array.from(block.querySelectorAll('ins')).map((el) => el.textContent)
    ).toEqual(['Abenteuer', 'mit dem Auto'])
    expect(scoreBadge('corrections')).toHaveClass('text-fl-warning')
    expect(
      screen.getByText('corrections').closest('div')?.querySelectorAll('li')
    ).toHaveLength(3)
  })

  it('keeps the red state and no corrections list for the unevaluated fallback', async () => {
    mockApi(lessonDetail({}), {
      id: 10,
      score: 0.5,
      feedback: 'Could not evaluate the answer.',
      correct_answer: 'Sample answer.',
      corrections: null,
    })
    const { container } = await renderLesson()

    await submitTextAnswer()

    await screen.findByText('Could not evaluate the answer.')
    const textarea = screen.getByPlaceholderText('yourAnswer')
    expect(textarea).toBeDisabled()
    expect(textarea.className).toContain('border-fl-error-fg/50')
    expect(scoreBadge('incorrect')).toHaveClass('text-fl-error-fg')
    expect(screen.queryByRole('img', { name: 'corrections' })).toBeNull()
    expect(screen.queryByText('corrections')).toBeNull()
    expect(container.querySelector('del')).toBeNull()
  })

  it('shows a partial score without corrections as red', async () => {
    mockApi(lessonDetail({}), {
      id: 10,
      score: 0.8,
      feedback: 'Good.',
      correct_answer: 'Sample answer.',
      corrections: [],
    })
    await renderLesson()

    await submitTextAnswer()

    await screen.findByText('Good.')
    expect(scoreBadge('incorrect')).toHaveClass('text-fl-error-fg')
    expect(screen.queryByText('corrections')).toBeNull()
  })
})
