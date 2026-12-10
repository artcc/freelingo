import {
  act,
  fireEvent,
  render,
  screen,
  waitFor,
  within,
} from '@testing-library/react'
import { beforeEach, expect, it, vi } from 'vitest'
import FeedbackPage from '@/app/(app)/feedback/page'
import { apiFetch } from '@/lib/api'

vi.mock('@/lib/api', () => ({ apiFetch: vi.fn() }))
vi.mock('next-intl', () => {
  const translate = (key: string) => key
  return { useLocale: () => 'en', useTranslations: () => translate }
})

beforeEach(() => {
  vi.mocked(apiFetch).mockReset()
})

it('retains the feedback draft on failure, then refreshes the board on success', async () => {
  const pending = Promise.withResolvers<Response>()
  const request = vi.mocked(apiFetch)
  request
    .mockResolvedValueOnce(Response.json({ items: [], total: 0 }))
    .mockReturnValueOnce(pending.promise)
    .mockResolvedValueOnce(new Response(null, { status: 201 }))
    .mockResolvedValueOnce(Response.json({ items: [], total: 0 }))
  render(<FeedbackPage />)
  await screen.findByText('noEntries')
  const opener = screen.getByRole('button', { name: 'newFeature' })
  opener.focus()
  fireEvent.click(opener)
  const dialog = within(
    screen.getByRole('dialog', { name: 'modalCreateTitleFeature' })
  )
  const title = dialog.getByLabelText('labelTitle')
  const description = dialog.getByLabelText('labelDescription')
  await waitFor(() => expect(title).toHaveFocus())
  fireEvent.change(title, { target: { value: ' My suggestion ' } })
  fireEvent.change(description, { target: { value: ' More practice ' } })
  const submit = dialog.getByRole('button', { name: 'submit' })
  fireEvent.click(submit)
  fireEvent.submit(submit.closest('form')!)
  expect(request).toHaveBeenCalledTimes(2)
  expect(dialog.getByRole('button', { name: 'cancel' })).toBeDisabled()
  await act(async () => pending.resolve(new Response(null, { status: 400 })))
  expect(dialog.getByRole('alert')).toHaveTextContent('errorSubmit')
  expect(title).toHaveValue(' My suggestion ')
  expect(description).toHaveValue(' More practice ')
  fireEvent.click(submit)
  await waitFor(() => expect(request).toHaveBeenCalledTimes(4))
  await screen.findByText('noEntries')
  expect(screen.queryByRole('dialog')).not.toBeInTheDocument()
  await waitFor(() => expect(opener).toHaveFocus())
  expect(request.mock.calls[2]).toEqual([
    '/api/feedback',
    expect.objectContaining({
      method: 'POST',
      body: JSON.stringify({
        type: 'feature',
        title: 'My suggestion',
        description: 'More practice',
      }),
    }),
  ])
})

it('does not offer to repeat a feedback creation with an unknown outcome', async () => {
  const request = vi.mocked(apiFetch)
  request
    .mockResolvedValueOnce(Response.json({ items: [], total: 0 }))
    .mockResolvedValueOnce(new Response(null, { status: 503 }))
  render(<FeedbackPage />)
  await screen.findByText('noEntries')
  fireEvent.click(screen.getByRole('button', { name: 'newFeature' }))
  const dialog = within(
    screen.getByRole('dialog', { name: 'modalCreateTitleFeature' })
  )
  const title = dialog.getByLabelText('labelTitle')
  const description = dialog.getByLabelText('labelDescription')
  fireEvent.change(title, { target: { value: 'Suggestion' } })
  fireEvent.change(description, { target: { value: 'More practice' } })
  fireEvent.click(dialog.getByRole('button', { name: 'submit' }))

  expect(await dialog.findByRole('alert')).toHaveTextContent(
    'submissionUnknown'
  )
  expect(title).toHaveValue('Suggestion')
  expect(description).toHaveValue('More practice')
  expect(title).toHaveAttribute('readonly')
  expect(dialog.queryByRole('button', { name: 'submit' })).toBeNull()
  const postCount = request.mock.calls.filter(
    ([url, options]) => url === '/api/feedback' && options?.method === 'POST'
  ).length
  expect(postCount).toBe(1)
  fireEvent.submit(title.closest('form')!)
  expect(
    request.mock.calls.filter(
      ([url, options]) => url === '/api/feedback' && options?.method === 'POST'
    )
  ).toHaveLength(postCount)
})
