'use client'

import {
  useCallback,
  useEffect,
  useLayoutEffect,
  useRef,
  useState,
} from 'react'
import { useTranslations } from 'next-intl'
import { apiFetch } from '@/lib/api'
import type { ExerciseContext } from '@/lib/exercise-generation'
import { useExerciseGeneration } from '@/hooks/useExerciseGeneration'
import { useTrialStatus } from '@/hooks/useTrialStatus'
import { useExerciseAnalytics } from '@/hooks/useExerciseAnalytics'
import { useLanguageStore, waitForLanguageSwitch } from '@/store/language'
import { FreemiumQuotaBanner } from '@/components/billing/FreemiumQuotaBanner'
import { PaywallBanner } from '@/components/billing/PaywallBanner'
import { PremiumResultOffer } from '@/components/billing/PremiumResultOffer'
import { MaintenanceGate } from '@/components/billing/MaintenanceBanner'
import { type ReadingExercise } from '@/types/api'
import { WordTooltip, useWordSave } from '@/components/ui/WordTooltip'
import { PageLoading } from '@/components/ui/page-loading'
import NoPlanBanner from '@/components/plan/NoPlanBanner'
import { ExerciseGenerationLoading } from '@/components/ui/exercise-generation-loading'
import { Pagination } from '@/components/ui/pagination'
import { TargetLanguageText } from '@/components/TargetLanguageText'
import { ExerciseTypeLabel } from '@/components/comprehension/ExerciseTypeLabel'
import { QuestionExplanation } from '@/components/comprehension/QuestionExplanation'
import {
  ReviewPrompt,
  getReviewPromptDismissal,
} from '@/components/reviews/ReviewPrompt'
import { shouldShowExerciseReviewPrompt } from '@/lib/review-prompt-triggers'
import { useFreemiumStore } from '@/store/freemium'
import {
  getFreemiumAccessFailure,
  useFreemiumAccessRecovery,
} from '@/lib/freemium-access'
import { useConfigStore } from '@/store/config'
import { useAuthStore, isSubscribed, isFreemiumTrialActive } from '@/store/auth'

// ---------------------------------------------------------------------------
// Types
// ---------------------------------------------------------------------------

interface CorrectAnswer {
  index: number
  correct: string
}

interface SubmitResult {
  attempt_id: number
  score: number
  xp_earned: number
  correct_answers: CorrectAnswer[]
}

interface AttemptItem {
  id: number
  score: number
  xp_earned: number
  completed_at: string
  exercise: ReadingExercise
  answers: Record<string, string>
  correct_answers: CorrectAnswer[]
}

type PageState =
  | 'loading'
  | 'idle'
  | 'generating'
  | 'exercise'
  | 'results'
  | 'history'
  | 'no-plan'

const HISTORY_PAGE_SIZE = 10

// ---------------------------------------------------------------------------
// Main page logic
// ---------------------------------------------------------------------------

function ReadingPage() {
  const t = useTranslations('reading')
  const tCommon = useTranslations('common')
  const tGeneration = useTranslations('exerciseGeneration')
  const activeLanguage = useLanguageStore((s) => s.activeLanguage)
  const activePlan = useLanguageStore(
    (s) => s.userLanguages.find((l) => l.is_active)?.plan
  )
  const needsRefresh = useLanguageStore((s) => s.needsRefresh)
  const sessionVersion = useAuthStore((s) => s.sessionVersion)
  const {
    start: startAnalytics,
    reset: resetAnalytics,
    headers: analyticsHeaders,
  } = useExerciseAnalytics('reading')
  const {
    selectedWord,
    tooltipPos,
    saveState,
    handleTextSelection,
    handleSaveWord,
    dismissTooltip,
  } = useWordSave()

  const [pageState, setPageState] = useState<PageState>('loading')
  const [exercise, setExercise] = useState<ReadingExercise | null>(null)
  const [exerciseContext, setExerciseContext] =
    useState<ExerciseContext | null>(null)
  const [historyContext, setHistoryContext] = useState<ExerciseContext | null>(
    null
  )
  const [answers, setAnswers] = useState<Record<string, string>>({})
  const [result, setResult] = useState<
    (SubmitResult & { sessionVersion: number }) | null
  >(null)
  const [history, setHistory] = useState<AttemptItem[]>([])
  const [historyTotal, setHistoryTotal] = useState(0)
  const [historyPage, setHistoryPage] = useState(0)
  const [historyLoading, setHistoryLoading] = useState(false)
  const [historyFailure, setHistoryFailure] = useState<
    'exhausted' | 'unavailable' | 'failed' | null
  >(null)
  const historyRequest = useRef<AbortController | null>(null)
  useLayoutEffect(() => {
    setHistory([])
    setHistoryContext(null)
    setHistoryTotal(0)
    setHistoryPage(0)
    setHistoryFailure(null)
    setHistoryLoading(false)
    return () => {
      historyRequest.current?.abort()
      historyRequest.current = null
    }
  }, [
    activeLanguage?.code,
    activePlan?.id,
    activePlan?.cefr_level,
    needsRefresh,
    sessionVersion,
  ])
  const [error, setError] = useState('')
  const [submitting, setSubmitting] = useState(false)
  const [reviewPromptOpen, setReviewPromptOpen] = useState(false)
  const attemptRequest = useRef<AbortController | null>(null)
  // Clear the previous attempt before the new exercise can receive an answer.
  useLayoutEffect(() => {
    setSubmitting(false)
    setReviewPromptOpen(false)
    return () => {
      attemptRequest.current?.abort()
      attemptRequest.current = null
      resetAnalytics()
    }
  }, [
    exercise,
    activeLanguage?.code,
    activePlan?.id,
    activePlan?.cefr_level,
    needsRefresh,
    sessionVersion,
    resetAnalytics,
  ])

  const textRef = useRef<HTMLDivElement>(null)
  const [isReplay, setIsReplay] = useState(false)
  const [generatingWarn, setGeneratingWarn] = useState(false)
  const generatingTimerRef = useRef<ReturnType<typeof setTimeout> | null>(null)

  const user = useAuthStore((s) => s.user)
  const stripeEnabled = useConfigStore((s) => s.stripeEnabled)
  const fetchFreemium = useFreemiumStore((s) => s.fetchStatus)
  const decrementFreemium = useFreemiumStore((s) => s.decrement)
  const freemiumStatus = useFreemiumStore((s) => s.status)
  const { accessDenied, reportAccessDenied } =
    useFreemiumAccessRecovery('reading')
  const { freemiumTrialActive } = useTrialStatus()
  const freemiumExhausted =
    accessDenied ||
    (stripeEnabled &&
      !isSubscribed(user, stripeEnabled) &&
      !freemiumTrialActive &&
      freemiumStatus &&
      freemiumStatus.reading_remaining <= 0)

  useEffect(() => {
    if (stripeEnabled && !isSubscribed(user, stripeEnabled)) {
      fetchFreemium()
    }
  }, [stripeEnabled, user, fetchFreemium])

  // Warn if exercise generation takes longer than 15 s
  useEffect(() => {
    if (pageState === 'generating') {
      setGeneratingWarn(false)
      generatingTimerRef.current = setTimeout(
        () => setGeneratingWarn(true),
        15_000
      )
    } else {
      if (generatingTimerRef.current) clearTimeout(generatingTimerRef.current)
      setGeneratingWarn(false)
    }
    return () => {
      if (generatingTimerRef.current) clearTimeout(generatingTimerRef.current)
    }
  }, [pageState])

  const onExercise = useCallback(
    (nextExercise: ReadingExercise, context: ExerciseContext) => {
      resetAnalytics()
      setExercise(nextExercise)
      setExerciseContext(context)
      setAnswers({})
      setResult(null)
      setIsReplay(false)
    },
    [resetAnalytics]
  )

  const { loadNext, generate, needsContext } = useExerciseGeneration({
    feature: 'reading',
    language: activeLanguage?.code,
    studyPlanId: activePlan?.id,
    level: activePlan?.cefr_level,
    onExercise,
    setPageState,
    setError,
    dismissTooltip,
    onAccessDenied: reportAccessDenied,
  })

  async function handleSubmit() {
    if (!exercise || !exerciseContext || attemptRequest.current) return
    const controller = new AbortController()
    const current = () => {
      const context = useLanguageStore.getState()
      const plan = context.userLanguages.find((l) => l.is_active)?.plan
      return (
        !controller.signal.aborted &&
        !context.isSwitching &&
        !context.needsRefresh &&
        context.activeLanguage?.code === activeLanguage?.code &&
        plan?.id === activePlan?.id &&
        plan?.cefr_level === activePlan?.cefr_level &&
        useAuthStore.getState().sessionVersion === sessionVersion
      )
    }
    if (!current()) return
    attemptRequest.current = controller
    setSubmitting(true)
    setError('')
    let quotaConfirmed = false
    const quotaAtStart = useFreemiumStore.getState().status
    let reconciliationStarted = false
    const tracksQuota =
      !isSubscribed(user, stripeEnabled) &&
      !isFreemiumTrialActive(user, stripeEnabled)
    const sameSession = () =>
      useAuthStore.getState().sessionVersion === sessionVersion
    const reconcileQuota = () => {
      if (tracksQuota && sameSession() && !reconciliationStarted) {
        reconciliationStarted = true
        void fetchFreemium(true)
      }
    }
    try {
      const res = await apiFetch('/api/reading/attempt', {
        method: 'POST',
        // Keep observing the POST after local cancellation: the server may
        // persist it and consume the user's global quota in another context.
        headers: { 'Content-Type': 'application/json', ...analyticsHeaders() },
        body: JSON.stringify({
          exercise_id: exercise.id,
          answers,
          replay: isReplay,
          context: exerciseContext,
        }),
      })
      if (!res.ok) {
        if (res.status >= 500 || res.status === 408) reconcileQuota()
        const d = (await res.json().catch(() => ({}))) as { detail?: unknown }
        await waitForLanguageSwitch(controller.signal)
        if (!current()) return
        const access = getFreemiumAccessFailure(res.status, d, 'reading')
        if (access === 'exhausted') {
          reportAccessDenied()
          return
        }
        setError(
          access === 'unavailable'
            ? tGeneration('unavailable')
            : d.detail === 'study_context_changed'
              ? tGeneration('contextChanged')
              : d.detail === 'already_attempted'
                ? t('alreadyAttempted')
                : t('errorSubmit')
        )
        return
      }
      quotaConfirmed = true
      if (tracksQuota && sameSession()) {
        // A newer snapshot may already include this POST's consumption.
        if (useFreemiumStore.getState().status === quotaAtStart)
          decrementFreemium('reading_remaining')
        else reconcileQuota()
      }
      const data = (await res.json()) as SubmitResult
      await waitForLanguageSwitch(controller.signal)
      if (!current()) return
      setResult({ ...data, sessionVersion })
      dismissTooltip()
      setPageState('results')
      if (
        shouldShowExerciseReviewPrompt(getReviewPromptDismissal(), !isReplay)
      ) {
        setReviewPromptOpen(true)
      }
    } catch {
      if (!quotaConfirmed) reconcileQuota()
      await waitForLanguageSwitch(controller.signal)
      if (current()) setError(t('errorSubmit'))
    } finally {
      if (attemptRequest.current === controller) {
        attemptRequest.current = null
        if (current()) setSubmitting(false)
      }
    }
  }

  async function loadHistory(pageIndex = 0) {
    historyRequest.current?.abort()
    const controller = new AbortController()
    historyRequest.current = controller
    const current = () => {
      const context = useLanguageStore.getState()
      const plan = context.userLanguages.find((item) => item.is_active)?.plan
      return (
        !controller.signal.aborted &&
        historyRequest.current === controller &&
        useAuthStore.getState().sessionVersion === sessionVersion &&
        context.activeLanguage?.code === activeLanguage?.code &&
        plan?.id === activePlan?.id &&
        plan?.cefr_level === activePlan?.cefr_level &&
        !context.isSwitching &&
        !context.needsRefresh
      )
    }
    if (!current()) return
    setPageState('history')
    setHistoryPage(pageIndex)
    setHistoryLoading(true)
    setHistoryFailure(null)
    try {
      const params = new URLSearchParams({
        skip: String(pageIndex * HISTORY_PAGE_SIZE),
        limit: String(HISTORY_PAGE_SIZE),
      })
      const res = await apiFetch(`/api/reading/history?${params.toString()}`, {
        signal: AbortSignal.any([
          controller.signal,
          AbortSignal.timeout(20_000),
        ]),
      })
      if (!res.ok) {
        const body: unknown = await res.json().catch(() => null)
        await waitForLanguageSwitch(controller.signal)
        if (!current()) return
        const access = getFreemiumAccessFailure(res.status, body, 'reading')
        setHistoryFailure(access ?? 'failed')
        if (access === 'exhausted') reportAccessDenied()
        return
      }
      const data = (await res.json()) as {
        context: ExerciseContext
        items: AttemptItem[]
        total: number
      }
      await waitForLanguageSwitch(controller.signal)
      if (!current()) return
      setHistory(data.items)
      setHistoryContext(data.context)
      setHistoryTotal(data.total)
    } catch {
      await waitForLanguageSwitch(controller.signal)
      if (current()) setHistoryFailure('failed')
    } finally {
      if (current()) setHistoryLoading(false)
      if (historyRequest.current === controller) historyRequest.current = null
    }
  }

  const allAnswered = exercise
    ? Object.keys(answers).length === exercise.questions.length
    : false
  const targetLanguageCode = exercise?.target_language ?? 'en-GB'

  // ── Loading ──────────────────────────────────────────────────────────────
  if (pageState === 'loading') {
    return <PageLoading />
  }

  if (pageState === 'no-plan') return <NoPlanBanner />

  // ── Generating (long-poll) ────────────────────────────────────────────────
  if (pageState === 'generating') {
    return (
      <ExerciseGenerationLoading
        label={t('generating')}
        description={t('generatingDesc')}
        warning={generatingWarn ? t('generatingLong') : undefined}
      />
    )
  }

  // ── History ───────────────────────────────────────────────────────────────
  if (pageState === 'history') {
    return (
      <div className="mx-auto max-w-4xl px-4 py-6 md:px-8">
        <div className="mb-6 flex items-center justify-between">
          <h1 className="text-fl-fg font-mono text-sm font-bold tracking-widest uppercase">
            {t('historyTitle')}
          </h1>
          <button
            onClick={loadNext}
            className="text-fl-muted-2 hover:text-fl-fg font-mono text-xs tracking-widest uppercase transition-colors"
          >
            {t('practiceMore')}
          </button>
        </div>

        {historyLoading ? (
          <PageLoading fullScreen={false} className="block p-5" />
        ) : historyFailure ? (
          <div className="space-y-4">
            {historyFailure === 'exhausted' ? (
              accessDenied && <PaywallBanner feature="reading" compact />
            ) : (
              <p role="alert" className="text-fl-error-fg text-sm">
                {historyFailure === 'unavailable'
                  ? tGeneration('unavailable')
                  : t('errorLoading')}
              </p>
            )}
            <button
              onClick={() => loadHistory(historyPage)}
              className="border-fl-border text-fl-fg border px-4 py-2 text-sm"
            >
              {tCommon('retry')}
            </button>
          </div>
        ) : history.length === 0 ? (
          <div className="border-fl-border bg-fl-surface border p-6 text-center">
            <p className="text-fl-muted-3 font-mono text-xs tracking-wide">
              {t('historyEmpty')}
            </p>
          </div>
        ) : (
          <div className="space-y-3">
            {history.map((item) => (
              <div
                key={item.id}
                className="border-fl-border bg-fl-surface border p-4"
              >
                <div className="mb-3 flex items-start justify-between gap-4">
                  <div className="min-w-0">
                    <p className="text-fl-fg truncate font-mono text-xs font-bold tracking-wide">
                      {item.exercise.topic}
                    </p>
                    <p className="text-fl-label text-fl-muted-3 mt-0.5 font-mono tracking-widest uppercase">
                      {item.exercise.level} ·{' '}
                      <ExerciseTypeLabel type={item.exercise.exercise_type} />
                    </p>
                  </div>
                  <div className="shrink-0 text-right">
                    <p className="text-fl-fg font-mono text-xs font-bold">
                      {item.score}/{item.exercise.questions.length}
                    </p>
                    <p className="text-fl-label text-fl-accent font-mono">
                      +{item.xp_earned} XP
                    </p>
                  </div>
                </div>
                <TargetLanguageText
                  as="p"
                  languageCode={item.exercise.target_language}
                  className="text-fl-muted-2 border-fl-border mb-3 line-clamp-3 border-t pt-3"
                >
                  {item.exercise.text}
                </TargetLanguageText>
                <button
                  onClick={() => {
                    resetAnalytics()
                    setExercise(item.exercise)
                    setExerciseContext(historyContext)
                    setAnswers({})
                    setResult(null)
                    setIsReplay(true)
                    setPageState('exercise')
                  }}
                  className="text-fl-muted-2 hover:text-fl-fg font-mono text-xs tracking-widest uppercase transition-colors"
                >
                  {t('practiceAgain')}
                </button>
              </div>
            ))}
          </div>
        )}

        {!historyFailure && (
          <Pagination
            page={historyPage}
            totalPages={Math.ceil(historyTotal / HISTORY_PAGE_SIZE)}
            loading={historyLoading}
            onPageChange={loadHistory}
            prevLabel={`← ${tCommon('back')}`}
            nextLabel={`${tCommon('next')} →`}
            className="mt-4"
          />
        )}
      </div>
    )
  }

  // ── Results ───────────────────────────────────────────────────────────────
  if (pageState === 'results' && result && exercise) {
    return (
      <div className="mx-auto max-w-4xl space-y-5 px-4 py-6 md:px-8">
        {/* Score card */}
        <div className="border-fl-border bg-fl-surface border p-5">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-fl-label text-fl-muted-3 font-mono tracking-widest uppercase">
                {t('resultsLabel')}
              </p>
              <p className="text-fl-fg mt-1 font-mono text-2xl font-bold">
                {result.score}/{exercise.questions.length}
              </p>
            </div>
            <div className="text-right">
              <p className="text-fl-label text-fl-muted-3 font-mono tracking-widest uppercase">
                XP
              </p>
              {isReplay && result.xp_earned === 0 ? (
                <p className="text-fl-label text-fl-muted-3 mt-1 font-mono">
                  {t('replayNoXp')}
                </p>
              ) : (
                <p className="text-fl-accent mt-1 font-mono text-xl font-bold">
                  +{result.xp_earned}
                </p>
              )}
            </div>
          </div>
        </div>

        <div>
          <p className="text-fl-label text-fl-muted-3 mb-2 font-mono tracking-widest uppercase">
            {t('textLabel')}
          </p>
          <div className="border-fl-border bg-fl-surface border p-5">
            <TargetLanguageText
              as="p"
              languageCode={exercise.target_language}
              className="reading-text text-fl-fg max-w-[70ch] whitespace-pre-wrap select-text"
            >
              {exercise.text}
            </TargetLanguageText>
          </div>
        </div>

        {/* Question review */}
        <div className="space-y-3">
          <p className="text-fl-label text-fl-muted-3 font-mono tracking-widest uppercase">
            {t('review')}
          </p>
          {exercise.questions.map((q) => {
            const correctKey = result.correct_answers.find(
              (c) => c.index === q.index
            )?.correct
            const userAnswer = answers[String(q.index)]
            const isCorrect = userAnswer === correctKey
            return (
              <div
                key={q.index}
                className={`border p-4 ${
                  isCorrect
                    ? 'border-fl-success/50 bg-fl-success/5'
                    : 'border-fl-error-fg/50 bg-fl-error-fg/5'
                }`}
              >
                <TargetLanguageText
                  as="p"
                  languageCode={targetLanguageCode}
                  className="text-fl-fg mb-3"
                >
                  {q.index + 1}. {q.question}
                </TargetLanguageText>
                <div className="space-y-1">
                  {Object.entries(q.options).map(([k, v]) => (
                    <div
                      key={k}
                      className={`px-3 py-1.5 ${
                        k === correctKey
                          ? 'text-fl-success font-bold'
                          : k === userAnswer && !isCorrect
                            ? 'text-fl-error-fg line-through'
                            : 'text-fl-muted-1'
                      }`}
                    >
                      <span className="text-fl-label font-mono font-bold">
                        {k}.
                      </span>{' '}
                      <TargetLanguageText languageCode={targetLanguageCode}>
                        {v}
                      </TargetLanguageText>
                    </div>
                  ))}
                </div>
                {exerciseContext && (
                  <QuestionExplanation
                    feature="reading"
                    attemptId={result.attempt_id}
                    questionIndex={q.index}
                    sourceText={exercise.text}
                    context={exerciseContext}
                    sessionVersion={result.sessionVersion}
                  />
                )}
              </div>
            )
          })}
        </div>

        {/* Actions */}
        <div className="flex gap-3 pt-1">
          <button
            onClick={loadNext}
            disabled={!!freemiumExhausted}
            className="border-fl-border bg-fl-surface text-fl-fg hover:bg-fl-surface-2 flex-1 border py-3 font-mono text-sm tracking-widest uppercase transition-colors disabled:cursor-not-allowed disabled:opacity-50"
          >
            {t('nextExercise')}
          </button>
          <button
            onClick={() => loadHistory(0)}
            className="border-fl-border bg-fl-surface text-fl-muted-2 hover:text-fl-fg hover:bg-fl-surface-2 border px-4 py-3 font-mono text-xs tracking-widest uppercase transition-colors"
          >
            {t('viewHistory')}
          </button>
        </div>
        {!isReplay && result.sessionVersion === sessionVersion && (
          <PremiumResultOffer
            feature="reading"
            blocked={reviewPromptOpen}
            accessExhausted={!!freemiumExhausted}
          />
        )}
        {isReplay && freemiumExhausted && (
          <PaywallBanner feature="reading" compact />
        )}
        <ReviewPrompt
          open={reviewPromptOpen}
          onClose={() => setReviewPromptOpen(false)}
          onSubmitted={() => setReviewPromptOpen(false)}
        />
      </div>
    )
  }

  // ── Idle (no exercises available) ─────────────────────────────────────────
  if (pageState === 'idle') {
    return (
      <div className="mx-auto max-w-4xl px-4 py-6 md:px-8">
        <div className="mb-6 flex items-center justify-between">
          <h1 className="text-fl-fg font-mono text-sm font-bold tracking-widest uppercase">
            {t('title')}
          </h1>
          <button
            onClick={() => loadHistory(0)}
            className="text-fl-muted-2 hover:text-fl-fg font-mono text-xs tracking-widest uppercase transition-colors"
          >
            {t('history')}
          </button>
        </div>

        {error && (
          <p className="text-fl-caption text-fl-error-fg mb-4 font-mono">
            {error}
          </p>
        )}

        <FreemiumQuotaBanner feature="reading" className="mb-4" />

        {freemiumExhausted && <PaywallBanner feature="reading" compact />}
        {(needsContext || !freemiumExhausted) && (
          <div className="border-fl-border bg-fl-surface flex flex-col items-center gap-5 border p-8 text-center">
            <p className="text-fl-muted-2 font-mono text-xs tracking-wide">
              {t('noExercises')}
            </p>
            <button
              onClick={needsContext ? loadNext : () => generate()}
              className="border-fl-border bg-fl-surface text-fl-fg hover:bg-fl-surface-2 border px-8 py-3 font-mono text-sm tracking-widest uppercase transition-colors"
            >
              {needsContext ? tCommon('retry') : t('generate')}
            </button>
          </div>
        )}
      </div>
    )
  }

  // ── Exercise ──────────────────────────────────────────────────────────────
  if (!exercise) return null

  return (
    <div className="mx-auto max-w-5xl px-4 py-6 md:px-8">
      {/* Header */}
      <div className="mb-6 flex flex-wrap items-start justify-between gap-3">
        <div>
          <h1 className="text-fl-fg font-mono text-sm font-bold tracking-widest uppercase">
            {t('title')}
          </h1>
          <p className="text-fl-label text-fl-muted-3 mt-0.5 font-mono tracking-widest uppercase">
            {exercise.level} ·{' '}
            <ExerciseTypeLabel type={exercise.exercise_type} /> ·{' '}
            {exercise.topic}
          </p>
        </div>
        <button
          onClick={() => loadHistory(0)}
          className="text-fl-muted-2 hover:text-fl-fg shrink-0 font-mono text-xs tracking-widest uppercase transition-colors"
        >
          {t('history')}
        </button>
      </div>

      <FreemiumQuotaBanner feature="reading" className="mb-4" />

      {freemiumExhausted && <PaywallBanner feature="reading" compact />}
      {/* Two-column on desktop, stacked on mobile */}
      <div className="flex flex-col gap-5 md:grid md:grid-cols-[55fr_45fr] md:gap-6">
        {/* Left: reading text */}
        <div>
          <p className="text-fl-label text-fl-muted-3 mb-2 font-mono tracking-widest uppercase">
            {t('textLabel')}
          </p>
          <div className="border-fl-border bg-fl-surface relative border p-5">
            <div
              ref={textRef}
              onPointerUp={() =>
                handleTextSelection(
                  exercise?.text ?? '',
                  exercise?.level ?? 'B1'
                )
              }
            >
              <TargetLanguageText
                as="p"
                languageCode={exercise.target_language}
                className="reading-text text-fl-fg word-selectable max-w-[70ch] cursor-text whitespace-pre-wrap select-text"
              >
                {exercise.text}
              </TargetLanguageText>
            </div>
          </div>
          <p className="text-fl-caption text-fl-muted-1 mt-2 text-center font-sans leading-relaxed">
            {t('selectWordHint')}
          </p>
        </div>

        {/* Right: questions */}
        <div>
          <p className="text-fl-label text-fl-muted-3 mb-2 font-mono tracking-widest uppercase">
            {t('questionsLabel')}
          </p>
          <div className="space-y-4">
            {exercise.questions.map((q) => (
              <div
                key={q.index}
                className="border-fl-border bg-fl-surface border p-4"
              >
                <TargetLanguageText
                  as="p"
                  languageCode={exercise.target_language}
                  onPointerUp={() =>
                    handleTextSelection(q.question, exercise.level)
                  }
                  className="text-fl-fg word-selectable mb-3 cursor-text select-text"
                >
                  {q.index + 1}. {q.question}
                </TargetLanguageText>
                <div className="space-y-2">
                  {Object.entries(q.options).map(([k, v]) => {
                    const selected = answers[String(q.index)] === k
                    return (
                      <button
                        key={k}
                        onClick={() => {
                          startAnalytics(exercise.id, exerciseContext, isReplay)
                          setAnswers((prev) => ({
                            ...prev,
                            [String(q.index)]: k,
                          }))
                        }}
                        className={`w-full border px-3 py-2 text-left transition-colors ${
                          selected
                            ? 'border-fl-accent text-fl-fg bg-fl-surface-2'
                            : 'border-fl-border text-fl-muted-1 hover:border-fl-muted-2 hover:text-fl-fg'
                        }`}
                      >
                        <span className="text-fl-label font-mono font-bold">
                          {k}.
                        </span>{' '}
                        <TargetLanguageText
                          languageCode={exercise.target_language}
                        >
                          {v}
                        </TargetLanguageText>
                      </button>
                    )
                  })}
                </div>
              </div>
            ))}
          </div>

          {error && (
            <p className="text-fl-caption text-fl-error-fg mt-3 font-mono">
              {error}
            </p>
          )}

          <button
            onClick={handleSubmit}
            disabled={!allAnswered || submitting || !!freemiumExhausted}
            className="border-fl-border bg-fl-fg text-fl-bg hover:bg-fl-fg/90 focus-visible:outline-fl-fg mt-4 w-full border py-3 font-mono text-sm font-bold tracking-widest uppercase transition-colors focus-visible:outline-2 focus-visible:outline-offset-2 disabled:cursor-not-allowed disabled:opacity-40"
          >
            {submitting ? '...' : t('submit')}
          </button>
        </div>
      </div>

      {/* Word-save tooltip */}
      {selectedWord && (
        <WordTooltip
          word={selectedWord}
          pos={tooltipPos}
          saveState={saveState}
          onSave={() => handleSaveWord()}
          onDismiss={dismissTooltip}
          labels={{
            saveWord: tCommon('saveWord'),
            wordSaved: tCommon('wordSaved'),
            wordAlreadySaved: tCommon('wordAlreadySaved'),
            wordSaveError: tCommon('wordSaveError'),
          }}
        />
      )}
    </div>
  )
}

export default function ReadingPageWrapper() {
  return (
    <MaintenanceGate>
      <ReadingPage />
    </MaintenanceGate>
  )
}
