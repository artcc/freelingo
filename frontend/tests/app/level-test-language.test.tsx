import { fireEvent, render, screen, within } from '@testing-library/react'
import { NextIntlClientProvider } from 'next-intl'
import { describe, expect, it, vi } from 'vitest'
import messages from '../../../messages/ja.json'
import LevelTestPage from '@/app/(app)/assessment/level-test/page'
import { apiFetch } from '@/lib/api'

vi.mock('@/lib/api', () => ({ apiFetch: vi.fn() }))
vi.mock('next/navigation', () => ({
  useRouter: () => ({ push: vi.fn() }),
  useSearchParams: () => new URLSearchParams('plan=42'),
}))

const question = {
  id: 'lt-001',
  skill: 'vocabulary',
  difficulty: 'A1',
  question: '哪一个是颜色？',
  options: ['蓝色', '桌子'],
  correct: '蓝色',
}

describe('level test in a Japanese interface', () => {
  const { levelTest, skills, startWarningConfirm } = messages.assessment

  it.each([
    { skill: 'vocabulary', expected: levelTest.result.extend },
    {
      skill: 'grammar',
      expected: levelTest.extendMessage.replace('{areas}', skills.grammar),
    },
  ])(
    'only names measured weaknesses when the missed question tests $skill',
    async ({ skill, expected }) => {
      const questions = [
        question,
        { ...question, id: 'lt-002' },
        { ...question, id: 'lt-003', skill },
      ]
      vi.mocked(apiFetch)
        .mockResolvedValueOnce(
          Response.json({
            plan_id: 42,
            cefr_level: 'A1',
            target_language: 'zh-CN',
            questions,
          })
        )
        .mockResolvedValueOnce(
          Response.json({
            score: 2 / 3,
            recommendation: 'extend',
            next_level: null,
          })
        )
      render(
        <NextIntlClientProvider locale="ja" messages={messages} timeZone="UTC">
          <LevelTestPage />
        </NextIntlClientProvider>
      )
      fireEvent.click(screen.getByRole('button', { name: startWarningConfirm }))
      await screen.findByText(question.question)
      for (const index of questions.keys()) {
        const last = index === questions.length - 1
        const option = last ? /桌子/ : /蓝色/
        fireEvent.click(screen.getByRole('radio', { name: option }))
        fireEvent.click(screen.getByRole('button', { name: levelTest.confirm }))
        const action = last ? levelTest.submit : levelTest.nextQuestion
        fireEvent.click(screen.getByRole('button', { name: `${action} →` }))
      }

      expect(await screen.findByText(expected)).toBeInTheDocument()
      expect(screen.queryByText(skills.reading, { exact: false })).toBeNull()
    }
  )

  it.each([
    { source: 'Chinese plan', targetLanguage: 'zh-CN', expectedLang: 'zh-CN' },
    {
      source: 'legacy response',
      targetLanguage: undefined,
      expectedLang: 'und',
    },
  ])(
    'marks learned content and interface text separately: $source',
    async ({ targetLanguage, expectedLang }) => {
      vi.mocked(apiFetch).mockResolvedValueOnce(
        Response.json({
          plan_id: 42,
          cefr_level: 'A1',
          target_language: targetLanguage,
          questions: [question],
        })
      )
      render(
        <NextIntlClientProvider locale="ja" messages={messages} timeZone="UTC">
          <div lang="ja">
            <LevelTestPage />
          </div>
        </NextIntlClientProvider>
      )
      fireEvent.click(
        screen.getByRole('button', {
          name: messages.assessment.startWarningConfirm,
        })
      )
      const prompt = await screen.findByText(question.question)
      expect(apiFetch).toHaveBeenCalledWith(
        '/api/assessment/level-test/questions/42'
      )
      const options = question.options.map((option) => screen.getByText(option))
      for (const text of [prompt, ...options]) {
        expect(text).toHaveAttribute('lang', expectedLang)
        if (targetLanguage) expect(text).toHaveClass('font-target-zh')
      }
      expect(screen.getByText('B.').closest('[lang]')).toHaveAttribute(
        'lang',
        'ja'
      )

      const answer = screen.getByRole('radio', { name: /桌子/ })
      fireEvent.click(answer)
      expect(answer).toBeChecked()
      const confirm = screen.getByRole('button', {
        name: messages.assessment.levelTest.confirm,
      })
      expect(confirm.closest('[lang]')).toHaveAttribute('lang', 'ja')
      fireEvent.click(confirm)
      expect(answer).toBeDisabled()

      const feedback = screen.getByText('✗ 不正解。正解：')
      expect(feedback.closest('[lang]')).toHaveAttribute('lang', 'ja')
      expect(within(feedback).getByText(question.correct)).toHaveAttribute(
        'lang',
        expectedLang
      )
    }
  )
})
