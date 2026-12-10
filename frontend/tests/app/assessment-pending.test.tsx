import { act, cleanup, fireEvent, render, screen } from '@testing-library/react'
import { afterEach, beforeEach, expect, it, vi } from 'vitest'
import AssessmentPage from '@/app/(app)/assessment/page'
import { getLanguageByCode } from '@/lib/target-languages'
import { useConfigStore } from '@/store/config'
import { useLanguageStore } from '@/store/language'

const { apiFetch } = vi.hoisted(() => ({ apiFetch: vi.fn() }))
vi.mock('@/lib/api', () => ({ apiFetch }))
vi.mock('next/navigation', () => ({ useRouter: () => ({ push: vi.fn() }) }))
vi.mock('next-intl', () => ({
  useLocale: () => 'en',
  useTranslations: () => (key: string) => key,
}))

const questions = ['First prompt', 'Second prompt'].map((question) => ({
  id: question,
  difficulty: 'A2',
  skill: 'grammar',
  question,
  options: ['Correct answer', 'Wrong answer'],
  correct: 'Correct answer',
}))

beforeEach(() => {
  useLanguageStore.setState({
    activeLanguage: getLanguageByCode('en-GB') ?? null,
  })
  useConfigStore.setState({ loaded: true, analyticsEnabled: false })
  apiFetch.mockReset().mockImplementation(async (url: string) => {
    if (url === '/api/assessment/bank?language=en-GB')
      return Response.json({ questions })
    return new Response(null, { status: 404 })
  })
})

afterEach(() => {
  cleanup()
  vi.useRealTimers()
  useLanguageStore.setState(useLanguageStore.getInitialState(), true)
  useConfigStore.setState(useConfigStore.getInitialState(), true)
})

it('records one answer per prompt and unlocks all actions on the next prompt', async () => {
  render(<AssessmentPage />)
  fireEvent.click(
    await screen.findByRole('button', { name: /hasExperienceOption/ })
  )
  fireEvent.click(screen.getByRole('button', { name: 'startWarningConfirm' }))

  vi.useFakeTimers({ toFake: ['setTimeout', 'clearTimeout'] })
  const first = screen.getByText(/prompt$/).textContent
  const answer = screen.getByRole('button', { name: /Correct answer/ })
  const dontKnow = screen.getByRole('button', { name: 'dontKnow' })
  act(() => {
    fireEvent.click(answer)
    fireEvent.click(dontKnow)
  })
  await act(() => vi.advanceTimersByTimeAsync(149))
  for (const option of screen.getAllByRole('button'))
    expect(option).toBeDisabled()
  await act(() => vi.advanceTimersByTimeAsync(1))
  const second = screen.getByText(/prompt$/).textContent
  expect(second).not.toBe(first)
  for (const option of screen.getAllByRole('button'))
    expect(option).toBeEnabled()
  fireEvent.click(screen.getByRole('button', { name: 'dontKnow' }))
  await act(() => vi.advanceTimersByTimeAsync(150))

  const evaluations = apiFetch.mock.calls.filter(
    ([url]) => url === '/api/assessment/evaluate'
  )
  expect(evaluations).toHaveLength(1)
  expect(JSON.parse(evaluations[0][1].body).answers).toEqual([
    expect.objectContaining({
      question_id: first,
      correct: true,
      dont_know: false,
    }),
    expect.objectContaining({
      question_id: second,
      correct: false,
      dont_know: true,
    }),
  ])
  expect(screen.getByRole('button', { name: 'retry' })).toBeEnabled()
})

it('locks the plan settings while creating and preserves the selection on rejection', async () => {
  render(<AssessmentPage />)
  fireEvent.click(await screen.findByRole('button', { name: /beginnerOption/ }))
  const duration = screen.getAllByRole('radio')[0]
  const goal = screen.getByRole('checkbox', { name: 'goals.listening' })
  fireEvent.click(duration)
  fireEvent.click(goal)

  const pending = Promise.withResolvers<Response>()
  apiFetch.mockResolvedValueOnce(pending.promise)
  const confirm = screen.getByRole('button', { name: /startMyPlan/ })
  act(() => {
    fireEvent.click(confirm)
    fireEvent.click(confirm)
  })
  expect(screen.getByRole('button', { name: 'buildingPlan' })).toBeDisabled()
  expect(screen.getByRole('button', { name: /back/ })).toBeDisabled()
  const choices = [
    ...screen.getAllByRole('radio'),
    ...screen.getAllByRole('checkbox'),
  ]
  for (const choice of choices) expect(choice).toBeDisabled()
  await act(async () => pending.resolve(new Response(null, { status: 503 })))
  expect(screen.getByRole('alert')).toHaveTextContent('errorMessage')
  expect(duration).toBeEnabled()
  expect(duration).toBeChecked()
  expect(goal).toBeChecked()
  expect(screen.getByRole('button', { name: /back/ })).toBeEnabled()
  expect(confirm).toBeEnabled()
  const completions = () =>
    apiFetch.mock.calls.filter(([url]) => url === '/api/assessment/complete')
  expect(completions()).toHaveLength(1)
  await act(async () => {
    fireEvent.click(confirm)
  })
  expect(completions()).toHaveLength(2)
  expect(completions()[1][1].body).toBe(completions()[0][1].body)
})
