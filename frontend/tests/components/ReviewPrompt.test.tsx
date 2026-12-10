import { beforeEach, describe, expect, it, vi } from 'vitest'
import { act, fireEvent, render, screen, waitFor } from '@testing-library/react'
import {
  ReviewPrompt,
  getReviewPromptDismissal,
} from '@/components/reviews/ReviewPrompt'

const { mockCreateReview, mockFetchMyReview } = vi.hoisted(() => ({
  mockCreateReview: vi.fn(),
  mockFetchMyReview: vi.fn(),
}))

vi.mock('@/lib/reviews', () => ({
  ReviewApiError: class ReviewApiError extends Error {
    constructor(readonly status: number) {
      super(`reviews_api_error_${status}`)
    }
  },
  createReview: mockCreateReview,
  fetchMyReview: mockFetchMyReview,
}))

const translations: Record<string, string> = {
  cancel: 'Cancel',
  commentLabel: 'Comment optional',
  ratingLabel: 'Rating required',
  ratingRequiredError: 'Please choose a rating before submitting.',
  star: 'star',
  stars: 'stars',
  submit: 'Submit',
}

const translate = (key: string, values?: { rating: number }) =>
  key === 'starsLabel'
    ? `${values?.rating} out of 5 stars`
    : (translations[key] ?? key)

vi.mock('next-intl', () => ({
  useTranslations: () => translate,
}))

describe('ReviewPrompt', () => {
  beforeEach(() => {
    mockCreateReview.mockReset()
    mockFetchMyReview
      .mockReset()
      .mockResolvedValue({ has_review: false, review: null })
    window.localStorage.clear()
  })

  it('does not submit without rating', async () => {
    render(<ReviewPrompt open onClose={() => {}} />)
    await screen.findByText('Rating required')
    fireEvent.click(screen.getByText('Submit'))
    expect(mockCreateReview).not.toHaveBeenCalled()
    expect(
      screen.getByText('Please choose a rating before submitting.')
    ).toBeDefined()
  })

  it('submits rating-only reviews', async () => {
    const onClose = vi.fn()
    mockCreateReview.mockResolvedValue({ id: 1, rating: 5 })
    let resolveReview!: (value: { has_review: boolean; review: null }) => void
    mockFetchMyReview.mockReturnValueOnce(
      new Promise<{ has_review: boolean; review: null }>((resolve) => {
        resolveReview = resolve
      })
    )
    render(<ReviewPrompt open onClose={onClose} />)
    expect(screen.getByText('checking')).toBeInTheDocument()
    expect(screen.queryByText('Rating required')).toBeNull()
    await act(async () => {
      resolveReview({ has_review: false, review: null })
    })
    await screen.findByText('Rating required')
    fireEvent.click(screen.getByLabelText('5 out of 5 stars'))
    await waitFor(() =>
      expect(
        screen.getByRole('radio', { name: '5 out of 5 stars' })
      ).toBeChecked()
    )
    fireEvent.click(screen.getByText('Submit'))
    await waitFor(() =>
      expect(mockCreateReview).toHaveBeenCalledWith(
        { rating: 5, comment: undefined },
        expect.any(AbortSignal)
      )
    )
    await waitFor(() => expect(onClose).toHaveBeenCalledOnce())
  })

  it('submits rating plus comment', async () => {
    mockCreateReview.mockResolvedValue({ id: 1, rating: 4 })
    let resolveReview!: (value: { has_review: boolean; review: null }) => void
    mockFetchMyReview.mockReturnValueOnce(
      new Promise<{ has_review: boolean; review: null }>((resolve) => {
        resolveReview = resolve
      })
    )
    render(<ReviewPrompt open onClose={() => {}} />)
    await act(async () => {
      resolveReview({ has_review: false, review: null })
    })
    await screen.findByText('Rating required')
    fireEvent.click(screen.getByLabelText('4 out of 5 stars'))
    await waitFor(() =>
      expect(
        screen.getByRole('radio', { name: '4 out of 5 stars' })
      ).toBeChecked()
    )
    fireEvent.change(screen.getByLabelText('Comment optional'), {
      target: { value: 'Helpful app' },
    })
    await waitFor(() =>
      expect(screen.getByLabelText('Comment optional')).toHaveValue(
        'Helpful app'
      )
    )
    fireEvent.click(screen.getByText('Submit'))
    await waitFor(() =>
      expect(mockCreateReview).toHaveBeenCalledWith(
        { rating: 4, comment: 'Helpful app' },
        expect.any(AbortSignal)
      )
    )
  })

  it('cancel stores dismissal and does not call backend create', async () => {
    const onClose = vi.fn()
    render(<ReviewPrompt open onClose={onClose} />)
    await screen.findByText('Rating required')
    fireEvent.click(screen.getByText('Cancel'))
    expect(mockCreateReview).not.toHaveBeenCalled()
    expect(onClose).toHaveBeenCalled()
    expect(getReviewPromptDismissal().count).toBe(1)
  })

  it('does not render prompt when user already has review', async () => {
    const onClose = vi.fn()
    mockFetchMyReview.mockResolvedValue({ has_review: true, review: { id: 1 } })
    render(<ReviewPrompt open onClose={onClose} />)
    await waitFor(() => expect(onClose).toHaveBeenCalledOnce())
    await waitFor(() =>
      expect(screen.queryByText('Rating required')).toBeNull()
    )
  })

  it('reconciles an ambiguous submission that was already saved without posting twice', async () => {
    const onClose = vi.fn()
    const onSubmitted = vi.fn()
    mockFetchMyReview
      .mockResolvedValueOnce({ has_review: false, review: null })
      .mockResolvedValueOnce({
        has_review: true,
        review: { id: 8, rating: 5 },
      })
    mockCreateReview.mockRejectedValueOnce(new Error('response lost'))
    render(<ReviewPrompt open onClose={onClose} onSubmitted={onSubmitted} />)
    fireEvent.click(
      await screen.findByRole('radio', { name: '5 out of 5 stars' })
    )
    fireEvent.click(screen.getByRole('button', { name: 'Submit' }))

    await waitFor(() => expect(mockCreateReview).toHaveBeenCalledOnce())
    await waitFor(() => expect(mockFetchMyReview).toHaveBeenCalledTimes(2))
    await waitFor(() => expect(onClose).toHaveBeenCalledOnce())
    expect(mockCreateReview).toHaveBeenCalledOnce()
    expect(mockFetchMyReview).toHaveBeenCalledTimes(2)
    expect(onSubmitted).not.toHaveBeenCalled()
    expect(screen.queryByRole('dialog')).not.toBeInTheDocument()
  })

  it('does not submit when review status check fails', async () => {
    mockFetchMyReview.mockRejectedValue(new Error('network error'))
    render(<ReviewPrompt open onClose={() => {}} />)
    await screen.findByText('statusError')
    expect(screen.queryByText('Submit')).toBeNull()
    expect(mockCreateReview).not.toHaveBeenCalled()
  })

  it('aborts a timed-out submission and keeps the draft available for retry', async () => {
    mockCreateReview.mockImplementationOnce(
      (_, signal: AbortSignal) =>
        new Promise((_, reject) => {
          signal.throwIfAborted()
          signal.addEventListener('abort', () => reject(signal.reason), {
            once: true,
          })
        })
    )
    const onClose = vi.fn()
    const onSubmitted = vi.fn()
    render(<ReviewPrompt open onClose={onClose} onSubmitted={onSubmitted} />)
    const radio = await screen.findByRole('radio', { name: '4 out of 5 stars' })
    expect(screen.getByRole('dialog', { name: 'title' })).toContainElement(
      radio
    )
    fireEvent.click(radio)
    const comment = screen.getByLabelText('Comment optional')
    fireEvent.change(comment, { target: { value: 'Keep my draft' } })
    const deadline = new AbortController()
    vi.spyOn(AbortSignal, 'timeout').mockReturnValueOnce(deadline.signal)
    const submit = screen.getByRole('button', { name: 'Submit' })
    fireEvent.click(submit)
    fireEvent.submit(submit.closest('form')!)
    expect(mockCreateReview).toHaveBeenCalledOnce()
    expect(screen.getByRole('button', { name: 'Cancel' })).toBeDisabled()
    await act(async () => deadline.abort())
    expect(screen.getByRole('alert')).toHaveTextContent('saveError')
    expect(submit).toBeEnabled()
    expect(radio).toBeChecked()
    expect(comment).toHaveValue('Keep my draft')
    expect(onSubmitted).not.toHaveBeenCalled()
    expect(onClose).not.toHaveBeenCalled()
  })

  it('ignores a submission that resolves just before the prompt unmounts', async () => {
    const pending = Promise.withResolvers<{ id: number; rating: number }>()
    mockCreateReview.mockReturnValueOnce(pending.promise)
    const onClose = vi.fn()
    const onSubmitted = vi.fn()
    const view = render(
      <ReviewPrompt open onClose={onClose} onSubmitted={onSubmitted} />
    )
    fireEvent.click(
      await screen.findByRole('radio', { name: '5 out of 5 stars' })
    )
    fireEvent.click(screen.getByRole('button', { name: 'Submit' }))
    const signal: AbortSignal = mockCreateReview.mock.calls[0][1]
    await act(async () => {
      pending.resolve({ id: 1, rating: 5 })
      view.unmount()
    })
    expect(signal.aborted).toBe(true)
    expect(onSubmitted).not.toHaveBeenCalled()
    expect(onClose).not.toHaveBeenCalled()
  })

  it('allows dismissal when local storage rejects writes', async () => {
    const onClose = vi.fn()
    vi.mocked(window.localStorage.setItem).mockImplementationOnce(() => {
      throw new DOMException('Storage unavailable', 'SecurityError')
    })
    render(<ReviewPrompt open onClose={onClose} />)
    fireEvent.click(await screen.findByRole('button', { name: 'Cancel' }))
    expect(onClose).toHaveBeenCalledOnce()
    expect(mockCreateReview).not.toHaveBeenCalled()
  })
})
