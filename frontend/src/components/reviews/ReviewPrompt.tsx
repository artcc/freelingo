'use client'

import { useEffect, useEffectEvent, useId, useState } from 'react'
import { useTranslations } from 'next-intl'
import { Loader2, Star, X } from 'lucide-react'
import { createReview, fetchMyReview } from '@/lib/reviews'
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
  window.localStorage.setItem(
    DISMISS_KEY,
    JSON.stringify({ count: current.count + 1, lastDismissedAt: Date.now() })
  )
}

interface ReviewPromptProps {
  open: boolean
  onClose: () => void
  onSubmitted?: (review: ReviewAdmin) => void
}

interface ReviewFormProps {
  initialReview?: ReviewAdmin | null
  submitLabel?: string
  cancelLabel?: string
  onCancel?: () => void
  onSubmit: (data: { rating: number; comment?: string }) => Promise<ReviewAdmin>
}

export function ReviewForm({
  initialReview,
  submitLabel,
  cancelLabel,
  onCancel,
  onSubmit,
}: ReviewFormProps) {
  const t = useTranslations('reviewPrompt')
  const tStars = useTranslations('landingReviews')
  const ratingGroup = useId()
  const [rating, setRating] = useState(initialReview?.rating ?? 0)
  const [comment, setComment] = useState(initialReview?.comment ?? '')
  const [submitting, setSubmitting] = useState(false)
  const [error, setError] = useState('')

  useEffect(() => {
    setRating(initialReview?.rating ?? 0)
    setComment(initialReview?.comment ?? '')
  }, [initialReview])

  async function handleSubmit() {
    if (!rating) {
      setError(t('ratingRequiredError'))
      return
    }
    setSubmitting(true)
    setError('')
    try {
      await onSubmit({ rating, comment: comment.trim() || undefined })
    } catch {
      setError(t('saveError'))
    } finally {
      setSubmitting(false)
    }
  }

  return (
    <>
      <div className="space-y-5 px-5 py-5">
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
                  type="radio"
                  name={ratingGroup}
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
            htmlFor="review-comment"
            className="text-fl-muted-2 mb-2 block font-mono text-xs tracking-widest uppercase"
          >
            {t('commentLabel')}
          </label>
          <textarea
            id="review-comment"
            value={comment}
            onChange={(event) => setComment(event.target.value)}
            maxLength={2000}
            rows={4}
            className="border-fl-border bg-fl-bg text-fl-fg placeholder:text-fl-muted-4 focus:border-fl-accent w-full resize-none border px-3 py-2 font-mono text-sm outline-none"
            placeholder={t('commentPlaceholder')}
          />
        </div>

        {error && <p className="text-fl-error-fg font-mono text-xs">{error}</p>}
      </div>

      <div className="flex gap-2 px-5 pb-5">
        {onCancel && (
          <button
            type="button"
            onClick={onCancel}
            className="fl-btn-secondary flex-1"
          >
            {cancelLabel ?? t('cancel')}
          </button>
        )}
        <button
          type="button"
          onClick={handleSubmit}
          disabled={submitting}
          className="fl-btn-primary flex-1"
        >
          {submitting && <Loader2 className="size-3.5 animate-spin" />}
          {submitLabel ?? t('submit')}
        </button>
      </div>
    </>
  )
}

export function ReviewPrompt({
  open,
  onClose,
  onSubmitted,
}: ReviewPromptProps) {
  const t = useTranslations('reviewPrompt')
  const [checking, setChecking] = useState(true)
  const [hasReview, setHasReview] = useState(false)
  const [error, setError] = useState('')
  const [statusCheckFailed, setStatusCheckFailed] = useState(false)
  const closeExistingReview = useEffectEvent(() => onClose())

  useEffect(() => {
    if (!open) {
      setChecking(true)
      setHasReview(false)
      return
    }
    let cancelled = false
    setChecking(true)
    setError('')
    setStatusCheckFailed(false)
    fetchMyReview()
      .then((data) => {
        if (cancelled) return
        setHasReview(data.has_review)
        if (data.has_review) closeExistingReview()
      })
      .catch(() => {
        if (cancelled) return
        setStatusCheckFailed(true)
        setError(t('statusError'))
      })
      .finally(() => {
        if (!cancelled) setChecking(false)
      })
    return () => {
      cancelled = true
    }
  }, [open, t])

  if (!open || hasReview) return null

  function handleCancel() {
    recordReviewPromptDismissal()
    onClose()
  }

  return (
    <div className="fixed inset-0 z-[180] flex items-center justify-center bg-black/70 p-4 backdrop-blur-sm">
      <div className="border-fl-border bg-fl-surface w-full max-w-md border shadow-2xl">
        <div className="border-fl-border flex items-center justify-between border-b px-5 py-4">
          <div>
            <p className="text-fl-label text-fl-muted-2 font-mono tracking-widest uppercase">
              {t('eyebrow')}
            </p>
            <h2 className="text-fl-fg mt-1 font-sans text-lg font-semibold tracking-tight">
              {t('title')}
            </h2>
          </div>
          <button
            type="button"
            onClick={handleCancel}
            className="fl-btn-icon"
            aria-label={t('closeLabel')}
          >
            <X className="size-4" />
          </button>
        </div>

        {checking ? (
          <div className="px-5 py-5">
            <div className="text-fl-muted-2 flex items-center gap-2 font-mono text-xs">
              <Loader2 className="size-4 animate-spin" /> {t('checking')}
            </div>
          </div>
        ) : statusCheckFailed ? (
          <div className="px-5 py-5">
            <p className="text-fl-error-fg font-mono text-xs">{error}</p>
          </div>
        ) : (
          <ReviewForm
            onCancel={handleCancel}
            onSubmit={async (data) => {
              const review = await createReview(data)
              onSubmitted?.(review)
              onClose()
              return review
            }}
          />
        )}
      </div>
    </div>
  )
}
