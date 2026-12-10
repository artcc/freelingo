'use client'

import { useEffect, useEffectEvent, useId, useRef, useState } from 'react'
import { useTranslations } from 'next-intl'
import { Loader2, Star, X } from 'lucide-react'
import { Modal, ModalClose, ModalTitle } from '@/components/ui/modal'
import {
  ReviewApiError,
  createReview,
  fetchMyReview,
  type CreateReviewInput,
} from '@/lib/reviews'
import type { ReviewAdmin } from '@/types/api'

const DISMISS_KEY = 'freelingo:reviewPromptDismissed'

export function getReviewPromptDismissal(): {
  count: number
  lastDismissedAt: number
} {
  if (typeof window === 'undefined') return { count: 0, lastDismissedAt: 0 }
  try {
    const raw = window.localStorage.getItem(DISMISS_KEY)
    if (!raw) return { count: 0, lastDismissedAt: 0 }
    const parsed = JSON.parse(raw) as {
      count?: number
      lastDismissedAt?: number
    }
    return {
      count: Number(parsed.count) || 0,
      lastDismissedAt: Number(parsed.lastDismissedAt) || 0,
    }
  } catch {
    return { count: 0, lastDismissedAt: 0 }
  }
}

export function recordReviewPromptDismissal(): void {
  if (typeof window === 'undefined') return
  const current = getReviewPromptDismissal()
  try {
    window.localStorage.setItem(
      DISMISS_KEY,
      JSON.stringify({ count: current.count + 1, lastDismissedAt: Date.now() })
    )
  } catch {
    // Dismissal is still available when the browser denies storage writes.
  }
}

interface ReviewPromptProps {
  open: boolean
  onClose: () => void
  onSubmitted?: (review: ReviewAdmin) => void
}

interface ReviewFormProps {
  inModal?: boolean
  initialReview?: ReviewAdmin | null
  submitLabel?: string
  submitError?: string
  cancelLabel?: string
  onCancel?: () => void
  onSubmit: (data: CreateReviewInput) => Promise<ReviewAdmin | void>
}

export function ReviewForm({
  inModal = false,
  initialReview,
  submitLabel,
  submitError,
  cancelLabel,
  onCancel,
  onSubmit,
}: ReviewFormProps) {
  const t = useTranslations('reviewPrompt')
  const tStars = useTranslations('landingReviews')
  const ratingGroup = useId()
  const firstRating = useRef<HTMLInputElement>(null)
  const pending = useRef(false)
  const [rating, setRating] = useState(initialReview?.rating ?? 0)
  const [comment, setComment] = useState(initialReview?.comment ?? '')
  const [submitting, setSubmitting] = useState(false)
  const [error, setError] = useState('')

  useEffect(() => {
    setRating(initialReview?.rating ?? 0)
    setComment(initialReview?.comment ?? '')
  }, [initialReview])

  async function handleSubmit(event: React.FormEvent) {
    event.preventDefault()
    if (pending.current) return
    if (!rating) {
      setError(t('ratingRequiredError'))
      firstRating.current?.focus()
      return
    }
    pending.current = true
    setSubmitting(true)
    setError('')
    try {
      await onSubmit({ rating, comment: comment.trim() || undefined })
    } catch {
      setError(t('saveError'))
    } finally {
      pending.current = false
      setSubmitting(false)
    }
  }

  return (
    <form
      onSubmit={handleSubmit}
      className={inModal ? 'flex min-h-0 flex-col' : undefined}
    >
      <div className={`${inModal ? 'fl-modal-body' : ''}space-y-5 px-5 py-5`}>
        <div>
          <p className="text-fl-label text-fl-muted-2 mb-3 font-mono tracking-widest uppercase">
            {t('ratingLabel')}
          </p>
          <div
            className="flex flex-wrap gap-2"
            role="radiogroup"
            aria-label={t('ratingGroupLabel')}
          >
            {[1, 2, 3, 4, 5].map((value) => (
              <label
                key={value}
                className={`has-focus-visible:outline-fl-accent relative inline-flex size-11 items-center justify-center border transition-colors has-focus-visible:outline-2 has-focus-visible:outline-offset-2 ${
                  value <= rating
                    ? 'border-fl-accent text-fl-accent'
                    : 'border-fl-border text-fl-muted-3 hover:text-fl-fg'
                }`}
              >
                <input
                  ref={value === 1 ? firstRating : undefined}
                  type="radio"
                  name={ratingGroup}
                  disabled={submitting}
                  checked={rating === value}
                  onChange={() => setRating(value)}
                  aria-label={tStars('starsLabel', { rating: value })}
                  className="sr-only"
                />
                <Star
                  aria-hidden="true"
                  className={value <= rating ? 'size-5 fill-current' : 'size-5'}
                />
              </label>
            ))}
          </div>
        </div>

        <div>
          <label
            htmlFor={`${ratingGroup}-comment`}
            className="text-fl-muted-2 mb-2 block font-mono text-xs tracking-widest uppercase"
          >
            {t('commentLabel')}
          </label>
          <textarea
            id={`${ratingGroup}-comment`}
            disabled={submitting}
            value={comment}
            onChange={(event) => setComment(event.target.value)}
            maxLength={2000}
            rows={4}
            className="border-fl-border bg-fl-bg text-fl-fg placeholder:text-fl-muted-4 focus:border-fl-accent w-full resize-none border px-3 py-2 font-mono text-sm outline-none"
            placeholder={t('commentPlaceholder')}
          />
        </div>

        {!submitting && (error || submitError) && (
          <p role="alert" className="text-fl-error-fg font-mono text-xs">
            {error || submitError}
          </p>
        )}
      </div>

      <div className="flex shrink-0 gap-2 px-5 pb-5">
        {inModal ? (
          <ModalClose disabled={submitting} className="fl-btn-secondary flex-1">
            {cancelLabel ?? t('cancel')}
          </ModalClose>
        ) : (
          onCancel && (
            <button
              type="button"
              onClick={onCancel}
              className="fl-btn-secondary flex-1"
            >
              {cancelLabel ?? t('cancel')}
            </button>
          )
        )}
        <button
          type="submit"
          disabled={submitting}
          aria-busy={submitting}
          className="fl-btn-primary flex-1"
        >
          {submitting && <Loader2 className="size-3.5 animate-spin" />}
          {submitLabel ?? t('submit')}
        </button>
      </div>
    </form>
  )
}

function reviewRequestSignal(lifetime: AbortSignal) {
  return AbortSignal.any([lifetime, AbortSignal.timeout(20_000)])
}

export function ReviewPrompt({ open, ...props }: ReviewPromptProps) {
  return open ? <OpenReviewPrompt {...props} /> : null
}

function OpenReviewPrompt({
  onClose,
  onSubmitted,
}: Omit<ReviewPromptProps, 'open'>) {
  const t = useTranslations('reviewPrompt')
  const tCommon = useTranslations('common')
  const [status, setStatus] = useState<
    'checking' | 'existing' | 'ready' | 'error' | 'unconfirmed' | 'notSaved'
  >('checking')
  const [submitting, setSubmitting] = useState(false)
  const lifetime = useRef<AbortController | null>(null)
  const closeExistingReview = useEffectEvent(() => onClose())

  useEffect(() => {
    const controller = new AbortController()
    lifetime.current = controller
    const signal = reviewRequestSignal(controller.signal)
    fetchMyReview(signal)
      .then((data) => {
        signal.throwIfAborted()
        setStatus(data.has_review ? 'existing' : 'ready')
        if (data.has_review) closeExistingReview()
      })
      .catch(() => {
        if (!controller.signal.aborted) setStatus('error')
      })
    return () => controller.abort()
  }, [])

  if (status === 'existing') return null

  function handleCancel() {
    recordReviewPromptDismissal()
    onClose()
  }

  async function reconcileReview(lifetimeSignal: AbortSignal) {
    const signal = reviewRequestSignal(lifetimeSignal)
    let hasReview: boolean
    try {
      const current = await fetchMyReview(signal)
      signal.throwIfAborted()
      hasReview = current.has_review
    } catch {
      if (!lifetimeSignal.aborted) setStatus('unconfirmed')
      return
    }

    // Another tab can create the review. Only the POST can attest to this submission.
    setStatus(hasReview ? 'existing' : 'notSaved')
    if (hasReview) onClose()
  }

  async function handleSubmit(data: CreateReviewInput) {
    const lifetimeSignal = lifetime.current!.signal
    setSubmitting(true)
    try {
      if (status === 'unconfirmed') {
        await reconcileReview(lifetimeSignal)
        return
      }

      const signal = reviewRequestSignal(lifetimeSignal)
      let review: ReviewAdmin
      try {
        review = await createReview(data, signal)
        signal.throwIfAborted()
      } catch (error) {
        if (lifetimeSignal.aborted) return
        if (
          error instanceof ReviewApiError &&
          error.status >= 400 &&
          error.status < 500 &&
          error.status !== 408 &&
          error.status !== 409
        ) {
          throw error
        }
        await reconcileReview(lifetimeSignal)
        return
      }
      onSubmitted?.(review)
      onClose()
    } finally {
      if (!lifetimeSignal.aborted) setSubmitting(false)
    }
  }

  return (
    <Modal
      open
      onClose={handleCancel}
      size="form"
      busy={submitting}
      dismissOnBackdrop={false}
    >
      <div className="border-fl-border flex shrink-0 items-center justify-between border-b px-5 py-4">
        <div>
          <p className="text-fl-label text-fl-muted-2 font-mono tracking-widest uppercase">
            {t('eyebrow')}
          </p>
          <ModalTitle className="text-fl-fg mt-1 font-sans text-lg font-semibold tracking-tight">
            {t('title')}
          </ModalTitle>
        </div>
        <ModalClose
          disabled={submitting}
          className="fl-btn-icon"
          aria-label={t('closeLabel')}
        >
          <X className="size-4" />
        </ModalClose>
      </div>

      {status === 'checking' ? (
        <div role="status" className="fl-modal-body px-5 py-5">
          <div className="text-fl-muted-2 flex items-center gap-2 font-mono text-xs">
            <Loader2 className="size-4 animate-spin" /> {t('checking')}
          </div>
        </div>
      ) : status === 'error' ? (
        <div className="fl-modal-body px-5 py-5">
          <p role="alert" className="text-fl-error-fg font-mono text-xs">
            {t('statusError')}
          </p>
        </div>
      ) : (
        <ReviewForm
          inModal
          onSubmit={handleSubmit}
          submitLabel={status === 'unconfirmed' ? tCommon('retry') : undefined}
          submitError={
            status === 'unconfirmed'
              ? t('statusError')
              : status === 'notSaved'
                ? t('saveError')
                : undefined
          }
        />
      )}
    </Modal>
  )
}
