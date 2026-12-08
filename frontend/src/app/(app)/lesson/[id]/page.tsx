'use client'

import {
  useCallback,
  useEffect,
  useLayoutEffect,
  useRef,
  useState,
} from 'react'
import { useParams, useRouter } from 'next/navigation'
import Link from 'next/link'
import { useLocale, useTranslations } from 'next-intl'
import { Check, Diff, X } from 'lucide-react'
import { apiFetch } from '@/lib/api'
import { useProgressStore } from '@/store/progress'
import { useLanguageStore, waitForLanguageSwitch } from '@/store/language'
import { useAuthStore, isSubscribed, isFreemiumTrialActive } from '@/store/auth'
import { getGrammarTopics, type GrammarTopic } from '@/data/grammar'
import { AudioPlayer } from '@/components/ui/AudioPlayer'
import { ExerciseAudioPlayer } from '@/components/ui/exercise-audio-player'
import { VoiceRecorder } from '@/components/ui/VoiceRecorder'
import { ConfirmDialog } from '@/components/ui/confirm-dialog'
import { LessonVoicePracticeButton } from '@/components/lesson/LessonVoicePracticeButton'
import { QuestionTranslation } from '@/components/lesson/QuestionTranslation'
import { WordTooltip, useWordSave } from '@/components/ui/WordTooltip'
import { PageLoading } from '@/components/ui/page-loading'
import { FreemiumQuotaBanner } from '@/components/billing/FreemiumQuotaBanner'
import { PaywallBanner } from '@/components/billing/PaywallBanner'
import { useFreemiumStore } from '@/store/freemium'
import { useTrialStatus } from '@/hooks/useTrialStatus'
import {
  getFreemiumAccessFailure,
  useFreemiumAccessRecovery,
} from '@/lib/freemium-access'
import { useConfigStore } from '@/store/config'
import { TargetLanguageText } from '@/components/TargetLanguageText'
import {
  ReviewPrompt,
  getReviewPromptDismissal,
} from '@/components/reviews/ReviewPrompt'
import { PremiumResultOffer } from '@/components/billing/PremiumResultOffer'
import {
  isPlanPositionComplete,
  shouldShowUnitReviewPrompt,
} from '@/lib/review-prompt-triggers'
import { cn } from '@/lib/utils'
import {
  annotateAnswer,
  type FreeWriteCorrection,
} from '@/lib/free-write-corrections'
import {
  formatLanguageName,
  getTargetLanguageTextClass,
} from '@/lib/target-languages'

interface ExerciseItem {
  id: number
  exercise_type: string
  question: string
  options: string[] | null
  correct_answer: string
  explanation: string | null
  native_explanation: string | null
  user_answer: string | null
  score: number | null
  feedback: string | null
  feedback_language: string | null
  feedback_answer_parts?: { before: string; after: string } | null
  corrections: FreeWriteCorrection[] | null
  native_hint: string | null
  question_translation?: string | null
  question_translation_language?: string | null
  listening_text?: string | null
  listening_ready?: boolean
}

interface LessonData {
  id: number
  study_plan_id: number
  title: string
  lesson_type: string
  cefr_level: string
  content: Record<string, unknown>
  is_completed: boolean
}

interface LessonVocabularyItem {
  word?: string
  definition?: string
  translation?: string | null
  example?: string
  example_translation?: string | null
  note?: string | null
  reading?: string | null
}

function getLessonUnitId(lesson: LessonData | null): string | null {
  const unitId = lesson?.content?.unit_id
  return typeof unitId === 'string' && unitId ? unitId : null
}

export default function LessonPage() {
  const params = useParams()
  const sessionVersion = useAuthStore((s) => s.sessionVersion)
  const userId = useAuthStore((s) => s.user?.id)
  return (
    <LessonContent key={JSON.stringify([params.id, sessionVersion, userId])} />
  )
}

function isListeningReady(exercise: ExerciseItem) {
  return (
    exercise.listening_ready === true &&
    typeof exercise.listening_text === 'string' &&
    exercise.listening_text.trim().length > 0 &&
    [...exercise.listening_text].length <= 5000 &&
    Array.isArray(exercise.options) &&
    exercise.options.length >= 2 &&
    exercise.options.every(
      (option) => typeof option === 'string' && option.trim()
    ) &&
    exercise.options.includes(exercise.correct_answer)
  )
}

function LessonContent() {
  const t = useTranslations('lesson')
  const tListening = useTranslations('listening')
  const tCommon = useTranslations('common')
  const tPlan = useTranslations('plan')
  const tError = useTranslations('error')
  const tLang = useTranslations('languages')
  const locale = useLocale()
  const params = useParams()
  const router = useRouter()
  const id = params.id as string
  const completeLesson = useProgressStore((s) => s.completeLesson)
  const activeLanguage = useLanguageStore((s) => s.activeLanguage)
  const user = useAuthStore((s) => s.user)
  const sessionVersion = useAuthStore((s) => s.sessionVersion)
  const stripeEnabled = useConfigStore((s) => s.stripeEnabled)
  const fetchFreemium = useFreemiumStore((s) => s.fetchStatus)
  const freemiumStatus = useFreemiumStore((s) => s.status)
  const { accessDenied, reportAccessDenied } =
    useFreemiumAccessRecovery('lessons')
  const { freemiumTrialActive } = useTrialStatus()
  const freemiumExhausted =
    accessDenied ||
    (stripeEnabled &&
      !isSubscribed(user, stripeEnabled) &&
      !freemiumTrialActive &&
      freemiumStatus &&
      freemiumStatus.lessons_remaining <= 0)
  const nativeLanguageName = user?.native_language
    ? formatLanguageName(tLang(user.native_language), locale)
    : ''
  const langAtLoad = useRef(activeLanguage?.code ?? null)
  const {
    selectedWord,
    tooltipPos,
    saveState,
    handleTextSelection,
    handleSaveWord,
    dismissTooltip,
  } = useWordSave()

  const [lesson, setLesson] = useState<LessonData | null>(null)
  const [lessonTargetLanguage, setLessonTargetLanguage] = useState<string>()
  const [exercises, setExercises] = useState<ExerciseItem[]>([])
  const [currentExercise, setCurrentExercise] = useState(0)
  const [answer, setAnswer] = useState('')
  const [evaluating, setEvaluating] = useState(false)
  const [voiceRecorderBusy, setVoiceRecorderBusy] = useState(false)
  const [completed, setCompleted] = useState(false)
  const [dayComplete, setDayComplete] = useState(false)
  const [reviewPromptOpen, setReviewPromptOpen] = useState(false)
  const [progressDayAtStart, setProgressDayAtStart] = useState(-1)
  const [grammarTopics, setGrammarTopics] = useState<GrammarTopic[]>([])

  useEffect(() => {
    getGrammarTopics(activeLanguage?.code ?? 'en-GB')
      .then(setGrammarTopics)
      .catch(() => setGrammarTopics([]))
  }, [activeLanguage?.code])

  useEffect(() => {
    if (stripeEnabled && !isSubscribed(user, stripeEnabled)) {
      fetchFreemium()
    }
  }, [stripeEnabled, user, fetchFreemium])

  const [loading, setLoading] = useState(true)
  const [loadError, setLoadError] = useState(false)
  const [submitError, setSubmitError] = useState(false)
  const [regeneratingExercise, setRegeneratingExercise] = useState(false)
  const [regenerateError, setRegenerateError] = useState<string | null>(null)
  const [showExitConfirm, setShowExitConfirm] = useState(false)
  const [loadingNativeExplanation, setLoadingNativeExplanation] =
    useState(false)
  const [nativeExplanationError, setNativeExplanationError] = useState(false)
  const [nativeExplanationOpen, setNativeExplanationOpen] = useState(false)
  const [
    loadingExerciseNativeExplanationId,
    setLoadingExerciseNativeExplanationId,
  ] = useState<number | null>(null)
  const [
    exerciseNativeExplanationErrorId,
    setExerciseNativeExplanationErrorId,
  ] = useState<number | null>(null)
  const [openNativeHintIds, setOpenNativeHintIds] = useState<Set<number>>(
    () => new Set()
  )
  const [loadingExerciseNativeHintId, setLoadingExerciseNativeHintId] =
    useState<number | null>(null)
  const [exerciseNativeHintErrorId, setExerciseNativeHintErrorId] = useState<
    number | null
  >(null)
  const completingLessonRef = useRef(false)
  const [completingLesson, setCompletingLesson] = useState(false)
  const [completionError, setCompletionError] = useState('')
  const completionController = useRef<AbortController | null>(null)
  const isReview = lesson?.is_completed ?? false
  const loadControllerRef = useRef<AbortController | null>(null)
  const operationRef = useRef<AbortController | null>(null)

  useLayoutEffect(() => {
    return () => {
      loadControllerRef.current?.abort()
      operationRef.current?.abort()
      completionController.current?.abort()
    }
  }, [])

  const loadLesson = useCallback(async () => {
    loadControllerRef.current?.abort()
    const controller = new AbortController()
    loadControllerRef.current = controller
    setLoading(true)
    try {
      const res = await apiFetch(`/api/lessons/${id}`, {
        signal: controller.signal,
      })
      if (!res.ok) throw new Error(`${res.status}`)
      const data = await res.json()
      if (controller.signal.aborted) return
      setLesson(data.lesson)
      setLessonTargetLanguage(data.target_language)
      setExercises(data.exercises)
      setNativeExplanationOpen(
        data.lesson?.cefr_level === 'A1' || data.lesson?.cefr_level === 'A2'
      )
    } catch {
      if (!controller.signal.aborted) setLoadError(true)
    } finally {
      if (!controller.signal.aborted) setLoading(false)
    }
  }, [id])

  useEffect(() => {
    loadLesson()
  }, [loadLesson])

  const generateNativeExplanation = async () => {
    setLoadingNativeExplanation(true)
    setNativeExplanationError(false)
    try {
      const res = await apiFetch(`/api/lessons/${id}/native-explanation`, {
        method: 'POST',
      })
      if (!res.ok) {
        setNativeExplanationError(true)
        return
      }
      const data = await res.json()
      if (data.native_explanation) {
        setLesson((prev) => {
          if (!prev) return prev
          return {
            ...prev,
            content: {
              ...prev.content,
              native_explanation: data.native_explanation,
            },
          }
        })
      }
    } catch {
      setNativeExplanationError(true)
    } finally {
      setLoadingNativeExplanation(false)
    }
  }

  const generateExerciseNativeExplanation = async (exerciseId: number) => {
    setLoadingExerciseNativeExplanationId(exerciseId)
    setExerciseNativeExplanationErrorId(null)
    try {
      const res = await apiFetch(
        `/api/lessons/exercises/${exerciseId}/native-explanation`,
        { method: 'POST' }
      )
      if (!res.ok) {
        setExerciseNativeExplanationErrorId(exerciseId)
        return
      }
      const data = await res.json()
      if (data.native_explanation) {
        setExercises((prev) =>
          prev.map((item) =>
            item.id === exerciseId
              ? { ...item, native_explanation: data.native_explanation }
              : item
          )
        )
      }
    } catch {
      setExerciseNativeExplanationErrorId(exerciseId)
    } finally {
      setLoadingExerciseNativeExplanationId(null)
    }
  }

  const showExerciseNativeHint = async (exerciseId: number) => {
    const existing = exercises.find((item) => item.id === exerciseId)
    setOpenNativeHintIds((prev) => new Set(prev).add(exerciseId))
    if (existing?.native_hint) return

    setLoadingExerciseNativeHintId(exerciseId)
    setExerciseNativeHintErrorId(null)
    try {
      const res = await apiFetch(
        `/api/lessons/exercises/${exerciseId}/native-hint`,
        { method: 'POST' }
      )
      if (!res.ok) {
        setExerciseNativeHintErrorId(exerciseId)
        return
      }
      const data = await res.json()
      if (data.native_hint) {
        setExercises((prev) =>
          prev.map((item) =>
            item.id === exerciseId
              ? { ...item, native_hint: data.native_hint }
              : item
          )
        )
      }
    } catch {
      setExerciseNativeHintErrorId(exerciseId)
    } finally {
      setLoadingExerciseNativeHintId(null)
    }
  }

  // Capture progress_day at the time the lesson starts (for day-complete detection)
  useEffect(() => {
    apiFetch('/api/study-plan/today')
      .then((r) => (r.ok ? r.json() : null))
      .then((d) => {
        if (d?.progress_day !== undefined) setProgressDayAtStart(d.progress_day)
      })
      .catch(() => {})
  }, [])

  // Redirect to plan page if the user switches language while viewing a lesson
  useEffect(() => {
    const current = activeLanguage?.code ?? null
    if (langAtLoad.current && current && current !== langAtLoad.current) {
      router.replace('/plan')
    }
  }, [activeLanguage?.code, router])

  // Restore the answer field whenever the active exercise changes
  // (seeds previous user_answer for already-answered exercises, clears for fresh ones)
  useEffect(() => {
    const ex = exercises[currentExercise]
    setAnswer(
      ex?.score !== null && ex?.score !== undefined
        ? (ex.user_answer ?? '')
        : ''
    )
    setRegenerateError(null)
  }, [currentExercise, exercises])

  // Navigation or regeneration can replace the selected text. Answers and
  // hints keep the question unchanged and must not close a tooltip mid-save.
  const activeQuestion = exercises[currentExercise]?.question
  useEffect(() => {
    dismissTooltip()
  }, [currentExercise, activeQuestion, dismissTooltip])

  async function submitAnswer(overrideAnswer?: string) {
    if (isReview || operationRef.current) return
    const finalAnswer = overrideAnswer ?? answer
    if (!finalAnswer.trim()) return
    const exercise = exercises[currentExercise]
    if (!exercise || exercise.score != null) return
    if (
      exercise.exercise_type === 'listening' &&
      (!isListeningReady(exercise) || !exercise.options?.includes(finalAnswer))
    ) {
      return
    }
    const controller = new AbortController()
    operationRef.current = controller
    setEvaluating(true)
    setSubmitError(false)
    try {
      const res = await apiFetch(
        `/api/lessons/exercises/${exercise.id}/answer`,
        {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ answer: finalAnswer }),
          signal: controller.signal,
        }
      )
      if (!res.ok) throw new Error(`${res.status}`)
      const result = await res.json()
      if (controller.signal.aborted) return
      setExercises((prev) =>
        prev.map((item) =>
          item.id === exercise.id
            ? {
                ...item,
                score: result.score,
                correct_answer: result.correct_answer ?? item.correct_answer,
                feedback: result.feedback,
                feedback_language: result.feedback_language ?? null,
                feedback_answer_parts: result.feedback_answer_parts ?? null,
                corrections: result.corrections ?? null,
                user_answer: finalAnswer,
              }
            : item
        )
      )
      if (overrideAnswer !== undefined) setAnswer(overrideAnswer)
      setSubmitError(false)
    } catch {
      if (!controller.signal.aborted) setSubmitError(true)
    } finally {
      if (operationRef.current === controller) operationRef.current = null
      if (!controller.signal.aborted) setEvaluating(false)
    }
  }

  async function regenerateCurrentExercise() {
    const exercise = exercises[currentExercise]
    if (
      !exercise ||
      exercise.score != null ||
      isReview ||
      operationRef.current ||
      voiceRecorderBusy
    )
      return

    const controller = new AbortController()
    operationRef.current = controller
    setRegeneratingExercise(true)
    setRegenerateError(null)
    try {
      const res = await apiFetch(
        `/api/lessons/exercises/${exercise.id}/regenerate`,
        { method: 'POST', signal: controller.signal }
      )
      if (controller.signal.aborted) return
      if (!res.ok) {
        setRegenerateError(
          res.status === 400 ? t('regenerateNotNeeded') : t('regenerateError')
        )
        return
      }
      const regenerated = await res.json()
      if (controller.signal.aborted) return
      setExercises((prev) =>
        prev.map((item) => (item.id === exercise.id ? regenerated : item))
      )
      setAnswer('')
      setSubmitError(false)
    } catch {
      if (!controller.signal.aborted) setRegenerateError(t('regenerateError'))
    } finally {
      if (operationRef.current === controller) operationRef.current = null
      if (!controller.signal.aborted) setRegeneratingExercise(false)
    }
  }

  function nextExercise() {
    if (operationRef.current) return
    if (currentExercise < exercises.length - 1) {
      setCurrentExercise(currentExercise + 1)
    }
  }

  async function completeLessonHandler() {
    if (completingLessonRef.current) return
    const controller = new AbortController()
    completionController.current = controller
    const current = () =>
      !controller.signal.aborted &&
      useAuthStore.getState().sessionVersion === sessionVersion &&
      useLanguageStore.getState().activeLanguage?.code ===
        activeLanguage?.code &&
      !useLanguageStore.getState().isSwitching
    if (!current()) return
    completingLessonRef.current = true
    setCompletingLesson(true)
    setCompletionError('')

    try {
      const completedUnitId = getLessonUnitId(lesson)
      const res = await apiFetch(`/api/lessons/${id}/complete`, {
        method: 'POST',
      })
      if (!res.ok) {
        const body: unknown = await res.json().catch(() => null)
        await waitForLanguageSwitch(controller.signal)
        if (!current()) return
        const access = getFreemiumAccessFailure(res.status, body, 'lessons')
        if (access === 'exhausted') reportAccessDenied()
        else setCompletionError(tCommon('errorMessage'))
        return
      }
      if (
        useAuthStore.getState().sessionVersion === sessionVersion &&
        !isSubscribed(user, stripeEnabled) &&
        !isFreemiumTrialActive(user, stripeEnabled)
      ) {
        await fetchFreemium(true)
      }
      await waitForLanguageSwitch(controller.signal)
      if (!current()) return
      if (lesson) completeLesson(lesson.id)
      // Detect if completing this lesson advanced the plan to the next day
      try {
        const todayRes = await apiFetch('/api/study-plan/today')
        if (todayRes.ok) {
          const d = await todayRes.json()
          await waitForLanguageSwitch(controller.signal)
          if (!current()) return
          if (progressDayAtStart >= 0 && d.progress_day > progressDayAtStart) {
            setDayComplete(true)
          }
          const nextUnitId = d.lessons?.find(
            (item: { unit_id?: string | null }) => item.unit_id
          )?.unit_id
          const planComplete = isPlanPositionComplete(d)
          const unitCompleted =
            !!completedUnitId &&
            ((!!nextUnitId && nextUnitId !== completedUnitId) || planComplete)
          if (
            shouldShowUnitReviewPrompt(
              getReviewPromptDismissal(),
              unitCompleted
            )
          ) {
            setReviewPromptOpen(true)
          }
        }
      } catch {
        // Non-fatal: failing to detect day-advance does not prevent lesson completion
      }
      await waitForLanguageSwitch(controller.signal)
      if (current()) setCompleted(true)
    } catch {
      await waitForLanguageSwitch(controller.signal)
      if (current()) setCompletionError(tCommon('errorMessage'))
    } finally {
      completingLessonRef.current = false
      if (!controller.signal.aborted) setCompletingLesson(false)
    }
  }

  if (loading) {
    return <PageLoading label={t('loading')} />
  }

  if (loadError) {
    return (
      <div className="flex min-h-[60vh] flex-col items-center justify-center gap-4 p-6">
        <p className="text-fl-muted-2 font-mono text-sm">{tError('body')}</p>
        <button
          onClick={() => {
            setLoadError(false)
            loadLesson()
          }}
          className="text-fl-accent font-mono text-xs tracking-widest uppercase underline"
        >
          {tError('retry')}
        </button>
        <Link
          href="/dashboard"
          className="text-fl-muted-3 font-mono text-xs tracking-widest uppercase underline"
        >
          {t('backToPlan')}
        </Link>
      </div>
    )
  }

  if (completingLesson) {
    return <PageLoading label={t('completing')} />
  }

  if (completed) {
    return (
      <>
        <div className="flex min-h-[60vh] flex-col items-center justify-center gap-6 p-6">
          <div className="border-fl-border bg-fl-surface w-full max-w-xl border px-6 py-10 text-center sm:px-10">
            <p className="text-fl-label text-fl-muted-2 mb-4 flex items-center justify-center gap-2 font-mono tracking-widest uppercase">
              <Check className="size-4 shrink-0" aria-hidden="true" />
              {tCommon('complete')}
            </p>
            <p className="text-fl-fg font-mono text-xl font-bold tracking-widest">
              {t('lessonDone')}
            </p>
            <p className="text-fl-muted-1 mt-3 font-mono text-sm">
              {lesson?.title}
            </p>
            {exercises.length > 0 && (
              <p className="text-fl-caption text-fl-muted-1 mt-4 font-mono">
                {t('exerciseSummary', {
                  completed: exercises.filter((item) => item.score != null)
                    .length,
                  total: exercises.length,
                })}
              </p>
            )}
            {dayComplete && (
              <div className="border-fl-accent/30 bg-fl-accent/5 mt-6 border px-6 py-4">
                <p className="text-fl-accent font-mono text-sm font-bold tracking-widest">
                  {t('dayComplete')}
                </p>
                <p className="text-fl-muted-1 mt-1 font-mono text-xs">
                  {t('dayCompleteMsg')}
                </p>
              </div>
            )}
            <div className="mt-8 flex flex-col items-center gap-4">
              {lesson && (
                <LessonVoicePracticeButton
                  lessonId={lesson.id}
                  title={lesson.title}
                  targetLanguage={lessonTargetLanguage}
                />
              )}
              <Link
                href="/plan"
                className="bg-fl-fg text-fl-bg hover:bg-fl-fg/90 focus-visible:outline-fl-fg px-8 py-3 font-mono text-sm font-bold tracking-widest uppercase transition-colors focus-visible:outline-2 focus-visible:outline-offset-2"
              >
                {t('backToPlan')}
              </Link>
              <Link
                href="/dashboard"
                className="text-fl-muted-1 hover:text-fl-fg focus-visible:outline-fl-fg font-mono text-xs underline underline-offset-4 transition-colors focus-visible:outline-2 focus-visible:outline-offset-2"
              >
                {tCommon('backToDashboard')}
              </Link>
            </div>
            <PremiumResultOffer
              feature="lessons"
              blocked={reviewPromptOpen}
              className="mt-6"
            />
          </div>
        </div>
        <ReviewPrompt
          open={reviewPromptOpen}
          onClose={() => setReviewPromptOpen(false)}
          onSubmitted={() => setReviewPromptOpen(false)}
        />
      </>
    )
  }

  const exercise = exercises[currentExercise]
  const isEvaluated = exercise?.score != null
  const isListening = exercise?.exercise_type === 'listening'
  const listeningReady = !!exercise && isListeningReady(exercise)
  const operationPending = evaluating || regeneratingExercise
  const isAnswerCorrect = (exercise?.score ?? 0) >= 1
  const exerciseCorrections = (exercise?.corrections ?? []).filter(
    (c) => c.original && c.corrected
  )
  // Amber only when the evaluator returned corrections with a partial score.
  // The LLM-unavailable fallback (score 0.5, no corrections) stays red/✕.
  const isPartiallyCorrect =
    exercise?.exercise_type === 'free_write' &&
    isEvaluated &&
    !isAnswerCorrect &&
    (exercise?.score ?? 0) > 0 &&
    exerciseCorrections.length > 0
  const answerSegments =
    exercise?.exercise_type === 'free_write' &&
    isEvaluated &&
    exercise?.user_answer &&
    exerciseCorrections.length > 0
      ? annotateAnswer(exercise.user_answer, exerciseCorrections)
      : null
  const showAnnotatedAnswer = !!answerSegments?.some((s) => s.type === 'fix')
  const isNativeHintOpen = exercise ? openNativeHintIds.has(exercise.id) : false
  const hasMultipleChoiceOptions =
    (exercise?.exercise_type === 'multiple_choice' ||
      (isListening && listeningReady)) &&
    Array.isArray(exercise.options) &&
    exercise.options.length > 0
  const targetLanguageCode =
    lessonTargetLanguage ?? activeLanguage?.code ?? 'en-GB'
  const explanation = lesson?.content?.explanation as
    Record<string, unknown> | undefined
  const nativeExplanation = lesson?.content?.native_explanation as
    Record<string, unknown> | undefined

  return (
    <>
      <div className="mx-auto max-w-4xl space-y-4 p-6">
        {!isReview && <FreemiumQuotaBanner feature="lessons" />}
        {isReview && lesson && (
          <LessonVoicePracticeButton
            lessonId={lesson.id}
            title={lesson.title}
            targetLanguage={lessonTargetLanguage}
          />
        )}
        {/* Lesson header */}
        <div className="border-fl-border bg-fl-surface border">
          <div className="border-fl-border flex items-center justify-between border-b px-6 py-4">
            <div className="flex items-center gap-2">
              <span className="text-fl-label text-fl-muted-2">●</span>
              <span className="text-fl-label text-fl-muted-2 font-mono tracking-widest uppercase">
                {t('label')}
              </span>
            </div>
            <div className="flex items-center gap-2">
              <span className="text-fl-hint text-fl-muted-2 border-fl-border border px-2 py-1 font-mono tracking-widest uppercase">
                {lesson?.cefr_level}
              </span>
              <span className="text-fl-hint text-fl-muted-2 border-fl-border border px-2 py-1 font-mono tracking-widest uppercase">
                {lesson?.lesson_type
                  ? ((
                      {
                        grammar: tPlan('lessonTypes.grammar'),
                        vocabulary: tPlan('lessonTypes.vocabulary'),
                        reading: tPlan('lessonTypes.reading'),
                        writing: tPlan('lessonTypes.writing'),
                        listening: tPlan('lessonTypes.listening'),
                        review: tPlan('lessonTypes.review'),
                        level_test: tPlan('lessonTypes.level_test'),
                      } as Record<string, string>
                    )[lesson.lesson_type] ?? lesson.lesson_type)
                  : ''}
              </span>
              <button
                onClick={() =>
                  isReview ? router.push('/plan') : setShowExitConfirm(true)
                }
                className="text-fl-muted-3 hover:text-fl-fg ml-1 font-mono text-lg leading-none transition-colors"
                aria-label={t('exit')}
              >
                ✕
              </button>
            </div>
          </div>
          <div className="px-6 py-5">
            <p className="text-fl-fg font-mono text-base font-bold tracking-wide">
              {lesson?.title}
            </p>
            {explanation && (
              <div className="mt-4 max-w-[70ch] space-y-3">
                {explanation.text != null && (
                  <TargetLanguageText
                    as="p"
                    languageCode={targetLanguageCode}
                    className="text-fl-muted-1 word-selectable cursor-text select-text"
                    onPointerUp={() =>
                      handleTextSelection(
                        String(explanation.text),
                        lesson?.cefr_level ?? 'B1'
                      )
                    }
                  >
                    {String(explanation.text)}
                  </TargetLanguageText>
                )}
                {(explanation.key_points as string[])?.length > 0 && (
                  <ul className="border-fl-border space-y-1 border-t pt-3">
                    {(explanation.key_points as string[]).map((kp, i) => (
                      <li key={i} className="text-fl-muted-1">
                        <span className="text-fl-muted-2 mr-2">·</span>
                        <TargetLanguageText languageCode={targetLanguageCode}>
                          {kp}
                        </TargetLanguageText>
                      </li>
                    ))}
                  </ul>
                )}
                {(explanation.examples as { sentence: string; note: string }[])
                  ?.length > 0 && (
                  <div className="border-fl-border space-y-2 border-t pt-3">
                    <p className="text-fl-label text-fl-muted-3 font-mono tracking-widest uppercase">
                      {t('examples')}
                    </p>
                    {(
                      explanation.examples as {
                        sentence: string
                        note: string
                      }[]
                    ).map((ex, i) => (
                      <div key={i} className="flex items-start gap-3">
                        <span className="text-fl-muted-3 mt-0.5">·</span>
                        <div className="min-w-0 flex-1">
                          <div className="flex flex-wrap items-center gap-2">
                            <TargetLanguageText
                              languageCode={targetLanguageCode}
                              className="text-fl-muted-1 italic"
                            >
                              {ex.sentence}
                            </TargetLanguageText>
                            <AudioPlayer
                              text={ex.sentence}
                              studyPlanId={lesson?.study_plan_id}
                              size="sm"
                            />
                          </div>
                          {ex.note && (
                            <p className="text-fl-muted-1 mt-0.5 font-sans text-sm leading-relaxed">
                              {ex.note}
                            </p>
                          )}
                        </div>
                      </div>
                    ))}
                  </div>
                )}
              </div>
            )}
            {/* Native explanation */}
            {nativeLanguageName && (
              <div className="border-fl-border mt-4 border-t pt-4">
                <button
                  type="button"
                  onClick={() => setNativeExplanationOpen((open) => !open)}
                  className="text-fl-label text-fl-muted-3 hover:text-fl-fg flex w-full items-center justify-between font-mono tracking-widest uppercase transition-colors"
                  aria-expanded={nativeExplanationOpen}
                >
                  <span>
                    {nativeExplanation ? t('savedHelp') : nativeLanguageName}
                  </span>
                  <span>{nativeExplanationOpen ? '−' : '+'}</span>
                </button>
                {nativeExplanationOpen &&
                  (nativeExplanation ? (
                    <div className="mt-3 max-w-[70ch] space-y-3">
                      {String(nativeExplanation.text ?? '') && (
                        <p className="text-fl-muted-1 text-base leading-relaxed">
                          {String(nativeExplanation.text)}
                        </p>
                      )}
                      {(nativeExplanation.key_points as string[])?.length >
                        0 && (
                        <ul className="space-y-1">
                          {(nativeExplanation.key_points as string[]).map(
                            (kp, i) => (
                              <li
                                key={i}
                                className="text-fl-muted-1 text-base leading-relaxed"
                              >
                                <span className="text-fl-muted-2 mr-2">·</span>
                                {kp}
                              </li>
                            )
                          )}
                        </ul>
                      )}
                      {(
                        nativeExplanation.examples as {
                          sentence: string
                          note: string
                        }[]
                      )?.length > 0 && (
                        <div className="space-y-2">
                          <p className="text-fl-label text-fl-muted-3 font-mono text-xs tracking-widest uppercase">
                            {t('examples')}
                          </p>
                          {(
                            nativeExplanation.examples as {
                              sentence: string
                              note: string
                            }[]
                          ).map((ex, i) => (
                            <div key={i} className="flex items-start gap-3">
                              <span className="text-fl-muted-3 mt-0.5 text-sm">
                                ·
                              </span>
                              <div className="min-w-0 flex-1">
                                <TargetLanguageText
                                  languageCode={targetLanguageCode}
                                  className="text-fl-muted-1 text-sm italic"
                                >
                                  {ex.sentence}
                                </TargetLanguageText>
                                {ex.note && (
                                  <p className="text-fl-muted-1 mt-0.5 text-sm leading-relaxed">
                                    {ex.note}
                                  </p>
                                )}
                              </div>
                            </div>
                          ))}
                        </div>
                      )}
                      {(
                        nativeExplanation.common_traps as {
                          mistake: string
                          fix: string
                        }[]
                      )?.length > 0 && (
                        <div className="border-fl-border space-y-2 border-t pt-3">
                          <p className="text-fl-label text-fl-muted-3 font-mono text-xs tracking-widest uppercase">
                            {t('commonTraps')}
                          </p>
                          {(
                            nativeExplanation.common_traps as {
                              mistake: string
                              fix: string
                            }[]
                          ).map((trap, i) => (
                            <div key={i} className="space-y-0.5">
                              <p className="text-fl-muted-2 text-sm">
                                {trap.mistake}
                              </p>
                              <p className="text-fl-muted-1 text-sm leading-relaxed">
                                {trap.fix}
                              </p>
                            </div>
                          ))}
                        </div>
                      )}
                      {(
                        nativeExplanation.mini_glossary as {
                          term: string
                          meaning: string
                          note?: string
                        }[]
                      )?.length > 0 && (
                        <div className="border-fl-border space-y-2 border-t pt-3">
                          <p className="text-fl-label text-fl-muted-3 font-mono text-xs tracking-widest uppercase">
                            {t('miniGlossary')}
                          </p>
                          {(
                            nativeExplanation.mini_glossary as {
                              term: string
                              meaning: string
                              note?: string
                            }[]
                          ).map((item, i) => (
                            <div key={i}>
                              <TargetLanguageText
                                languageCode={targetLanguageCode}
                                className="text-fl-muted-1 text-sm font-bold"
                              >
                                {item.term}
                              </TargetLanguageText>
                              <p className="text-fl-muted-2 text-sm">
                                {item.meaning}
                              </p>
                              {item.note && (
                                <p className="text-fl-muted-1 text-sm leading-relaxed">
                                  {item.note}
                                </p>
                              )}
                            </div>
                          ))}
                        </div>
                      )}
                    </div>
                  ) : (
                    <div className="mt-3 text-center">
                      <button
                        onClick={generateNativeExplanation}
                        disabled={loadingNativeExplanation}
                        className="text-fl-hint text-fl-muted-3 hover:text-fl-fg font-mono text-sm transition-colors"
                      >
                        {loadingNativeExplanation
                          ? '...'
                          : nativeExplanationError
                            ? tCommon('retry')
                            : `${t('showNativeExplanation')} ${nativeLanguageName}`}
                      </button>
                    </div>
                  ))}
              </div>
            )}
          </div>
        </div>

        {/* Exercise */}
        {exercise && (
          <div className="border-fl-border bg-fl-surface border">
            <div className="border-fl-border flex flex-wrap items-center justify-between gap-3 border-b px-6 py-4">
              <div className="flex items-center gap-2">
                <span className="text-fl-label text-fl-muted-2">●</span>
                <span className="text-fl-caption text-fl-muted-1 font-mono tracking-widest uppercase">
                  {t('exercise')} {currentExercise + 1} / {exercises.length}
                </span>
              </div>
              <div className="flex flex-wrap items-center gap-3">
                <span className="text-fl-hint text-fl-muted-2 border-fl-border border px-2 py-1 font-mono tracking-widest uppercase">
                  {(
                    {
                      multiple_choice: t('exerciseTypeMultipleChoice'),
                      fill_blank: t('exerciseTypeFillBlank'),
                      free_write: t('exerciseTypeFreeWrite'),
                      pronunciation: t('exerciseTypePronunciation'),
                      listening: tPlan('lessonTypes.listening'),
                    } as Record<string, string>
                  )[exercise.exercise_type] ?? exercise.exercise_type}
                </span>
                {!isEvaluated && !isReview && (
                  <button
                    type="button"
                    onClick={regenerateCurrentExercise}
                    disabled={operationPending || voiceRecorderBusy}
                    className="text-fl-caption text-fl-muted-1 hover:text-fl-fg border-fl-border hover:border-fl-border-2 border px-2 py-1 font-mono tracking-widest uppercase transition-colors disabled:opacity-50"
                  >
                    {regeneratingExercise
                      ? t('regeneratingExercise')
                      : t('regenerateExercise')}
                  </button>
                )}
              </div>
            </div>

            {/* Progress bar */}
            <div className="bg-fl-border h-1">
              <div
                className="bg-fl-accent h-full transition-[width] duration-300 motion-reduce:transition-none"
                style={{
                  width: `${Math.round(((currentExercise + 1) / exercises.length) * 100)}%`,
                }}
              />
            </div>

            <div className="space-y-5 px-6 py-6">
              <TargetLanguageText
                as="p"
                languageCode={targetLanguageCode}
                className="text-fl-fg word-selectable cursor-text select-text"
                onPointerUp={() =>
                  handleTextSelection(
                    exercise.question,
                    lesson?.cefr_level ?? 'B1'
                  )
                }
              >
                {exercise.question}
              </TargetLanguageText>
              {user?.native_language && !regeneratingExercise && (
                <QuestionTranslation
                  key={JSON.stringify([
                    id,
                    exercise.id,
                    exercise.question,
                    user.id,
                    sessionVersion,
                    user.native_language,
                    targetLanguageCode,
                  ])}
                  exerciseId={exercise.id}
                  question={exercise.question}
                  nativeLanguage={user.native_language}
                  nativeLanguageName={nativeLanguageName}
                  translation={exercise.question_translation}
                  translationLanguage={exercise.question_translation_language}
                />
              )}
              {regenerateError && (
                <p className="text-fl-error font-mono text-xs">
                  {regenerateError}
                </p>
              )}

              {isListening && !listeningReady && (
                <p role="status" className="text-fl-muted-1 text-sm">
                  {t(
                    isReview || isEvaluated
                      ? 'listeningUnavailable'
                      : 'listeningIncomplete'
                  )}
                </p>
              )}
              {isListening &&
                listeningReady &&
                lesson &&
                !regeneratingExercise && (
                  <ExerciseAudioPlayer
                    exerciseId={exercise.id}
                    tts={{
                      text: exercise.listening_text!,
                      studyPlanId: lesson.study_plan_id,
                    }}
                  />
                )}
              {isListening &&
                (isEvaluated || isReview) &&
                exercise.listening_text && (
                  <div className="border-fl-border space-y-2 border px-4 py-3">
                    <p className="text-fl-label text-fl-muted-2 font-mono tracking-widest uppercase">
                      {tListening('transcript')}
                    </p>
                    <TargetLanguageText
                      as="p"
                      languageCode={lessonTargetLanguage}
                      className="text-fl-muted-1 whitespace-pre-wrap"
                    >
                      {exercise.listening_text}
                    </TargetLanguageText>
                  </div>
                )}

              {nativeLanguageName &&
                (!isEvaluated ||
                  (isNativeHintOpen && exercise.native_hint)) && (
                  <div className="border-fl-border bg-fl-bg border px-4 py-3">
                    {isNativeHintOpen && exercise.native_hint ? (
                      <div className="space-y-2">
                        <p className="text-fl-label text-fl-muted-3 font-mono tracking-widest">
                          {t('hint')}
                        </p>
                        <p className="text-fl-muted-1 max-w-[70ch] text-sm leading-relaxed">
                          {exercise.native_hint}
                        </p>
                      </div>
                    ) : (
                      <button
                        type="button"
                        onClick={() => showExerciseNativeHint(exercise.id)}
                        disabled={loadingExerciseNativeHintId === exercise.id}
                        className="text-fl-hint text-fl-muted-3 hover:text-fl-fg font-mono text-sm transition-colors disabled:opacity-50"
                      >
                        {loadingExerciseNativeHintId === exercise.id
                          ? '...'
                          : exerciseNativeHintErrorId === exercise.id
                            ? tCommon('retry')
                            : exercise.native_hint
                              ? t('hint')
                              : `${t('showNativeHint')} ${nativeLanguageName}`}
                      </button>
                    )}
                  </div>
                )}

              {hasMultipleChoiceOptions ? (
                <div className="space-y-2">
                  {exercise.options!.map((opt) => {
                    const isSelected = answer === opt
                    const isCorrect =
                      isEvaluated && opt === exercise.correct_answer
                    const isWrongSelection =
                      isEvaluated && isSelected && !isCorrect
                    return (
                      <button
                        key={opt}
                        aria-pressed={isSelected}
                        disabled={
                          isEvaluated ||
                          isReview ||
                          operationPending ||
                          (isListening && !listeningReady)
                        }
                        onClick={() => setAnswer(opt)}
                        className={`flex w-full items-center justify-between gap-3 border px-4 py-3 text-left transition-colors disabled:opacity-100 ${
                          isCorrect
                            ? 'text-fl-fg border-fl-success/50 bg-fl-success/5'
                            : isWrongSelection
                              ? 'text-fl-fg border-fl-error-fg/50 bg-fl-error-fg/5'
                              : isSelected
                                ? 'border-fl-accent bg-fl-accent text-fl-accent-fg'
                                : 'border-fl-border text-fl-muted-1 hover:border-fl-border-2 hover:text-fl-fg'
                        }`}
                      >
                        <TargetLanguageText
                          languageCode={targetLanguageCode}
                          className="min-w-0 flex-1"
                        >
                          {opt}
                        </TargetLanguageText>
                        {isCorrect && (
                          <span
                            role="img"
                            aria-label={t('correct')}
                            className="text-fl-success shrink-0"
                          >
                            <Check className="size-4" aria-hidden="true" />
                          </span>
                        )}
                        {isWrongSelection && (
                          <span
                            role="img"
                            aria-label={t('incorrect')}
                            className="text-fl-error-fg shrink-0"
                          >
                            <X className="size-4" aria-hidden="true" />
                          </span>
                        )}
                      </button>
                    )
                  })}
                </div>
              ) : isListening ? (
                (isReview || isEvaluated) && exercise.user_answer ? (
                  <TargetLanguageText
                    as="p"
                    languageCode={lessonTargetLanguage}
                  >
                    {exercise.user_answer}
                  </TargetLanguageText>
                ) : null
              ) : exercise.exercise_type === 'pronunciation' ? (
                <div className="space-y-4">
                  {/* Target phrase + listen button */}
                  <div className="border-fl-border bg-fl-bg flex flex-wrap items-center gap-3 border px-4 py-4">
                    <TargetLanguageText
                      languageCode={targetLanguageCode}
                      className="text-fl-fg flex-1 font-bold"
                    >
                      {exercise.correct_answer}
                    </TargetLanguageText>
                    <AudioPlayer
                      text={exercise.correct_answer}
                      studyPlanId={lesson?.study_plan_id}
                      size="md"
                    />
                  </div>
                  {exercise.options?.[0] && (
                    <TargetLanguageText
                      as="p"
                      languageCode={targetLanguageCode}
                      className="text-fl-muted-1"
                    >
                      {exercise.options[0]}
                    </TargetLanguageText>
                  )}
                  {!isEvaluated && !isReview && lesson && (
                    <VoiceRecorder
                      studyPlanId={lesson.study_plan_id}
                      onTranscription={(text) => submitAnswer(text)}
                      onBusyChange={setVoiceRecorderBusy}
                      maxSeconds={8}
                      disabled={operationPending}
                    />
                  )}
                  {evaluating && (
                    <p className="text-fl-hint text-fl-muted-3 animate-pulse font-mono tracking-widest uppercase">
                      {tCommon('checking')}
                    </p>
                  )}
                </div>
              ) : (
                <div className="relative">
                  {showAnnotatedAnswer && answerSegments ? (
                    <div
                      lang={targetLanguageCode}
                      className={cn(
                        getTargetLanguageTextClass(targetLanguageCode),
                        'bg-fl-bg text-fl-fg min-h-[90px] w-full border px-4 py-3 pr-10 whitespace-pre-wrap',
                        isAnswerCorrect
                          ? 'border-fl-success/50'
                          : isPartiallyCorrect
                            ? 'border-fl-warning/50'
                            : 'border-fl-error-fg/50'
                      )}
                    >
                      {answerSegments.map((segment, index) =>
                        segment.type === 'plain' ? (
                          <span key={index}>{segment.text}</span>
                        ) : (
                          <span key={index}>
                            <del className="text-fl-error-fg decoration-fl-error-fg/70 line-through">
                              {segment.original}
                            </del>{' '}
                            <ins className="text-fl-success decoration-fl-success/70 font-semibold">
                              {segment.corrected}
                            </ins>
                          </span>
                        )
                      )}
                    </div>
                  ) : (
                    <textarea
                      className={cn(
                        getTargetLanguageTextClass(targetLanguageCode),
                        'bg-fl-bg border-fl-border text-fl-fg placeholder:text-fl-muted-4 focus:border-fl-border-2 min-h-[90px] w-full resize-y border px-4 py-3 transition-colors focus:outline-none disabled:opacity-100',
                        isEvaluated && 'pr-10',
                        isEvaluated &&
                          (isAnswerCorrect
                            ? 'border-fl-success/50'
                            : isPartiallyCorrect
                              ? 'border-fl-warning/50'
                              : 'border-fl-error-fg/50')
                      )}
                      placeholder={t('yourAnswer')}
                      value={answer}
                      onChange={(e) => setAnswer(e.target.value)}
                      disabled={isEvaluated || isReview || operationPending}
                    />
                  )}
                  {isEvaluated && (
                    <span
                      role="img"
                      aria-label={
                        isAnswerCorrect
                          ? t('correct')
                          : isPartiallyCorrect
                            ? t('corrections')
                            : t('incorrect')
                      }
                      className={`absolute top-3 right-3 ${
                        isAnswerCorrect
                          ? 'text-fl-success'
                          : isPartiallyCorrect
                            ? 'text-fl-warning'
                            : 'text-fl-error-fg'
                      }`}
                    >
                      {isAnswerCorrect ? (
                        <Check className="size-4" aria-hidden="true" />
                      ) : isPartiallyCorrect ? (
                        <Diff className="size-4" aria-hidden="true" />
                      ) : (
                        <X className="size-4" aria-hidden="true" />
                      )}
                    </span>
                  )}
                </div>
              )}

              {!isEvaluated && !isReview ? (
                exercise.exercise_type !== 'pronunciation' ? (
                  <>
                    <button
                      onClick={() => submitAnswer()}
                      disabled={
                        operationPending ||
                        !answer.trim() ||
                        (isListening &&
                          (!listeningReady ||
                            !exercise.options?.includes(answer)))
                      }
                      className="bg-fl-fg text-fl-bg hover:bg-fl-fg/90 focus-visible:outline-fl-fg w-full py-3 font-mono text-sm font-bold tracking-widest uppercase transition-colors focus-visible:outline-2 focus-visible:outline-offset-2 disabled:opacity-40"
                    >
                      {evaluating ? tCommon('checking') : t('submitAnswer')}
                    </button>
                    {submitError && (
                      <p className="text-fl-error font-mono text-xs">
                        {tError('title')}
                      </p>
                    )}
                  </>
                ) : null
              ) : (
                <div className="space-y-4">
                  {exercise.feedback && (
                    <div className="border-fl-border border px-4 py-4">
                      <p className="text-fl-label text-fl-muted-2 mb-2 font-mono tracking-widest uppercase">
                        {t('feedback')}
                      </p>
                      <p
                        lang={exercise.feedback_language ?? ''}
                        dir="auto"
                        className="text-fl-muted-1 max-w-[70ch] text-base leading-relaxed"
                      >
                        {exercise.feedback_answer_parts ? (
                          <>
                            {exercise.feedback_answer_parts.before}
                            <TargetLanguageText
                              languageCode={targetLanguageCode}
                            >
                              {exercise.correct_answer}
                            </TargetLanguageText>
                            {exercise.feedback_answer_parts.after}
                          </>
                        ) : (
                          exercise.feedback
                        )}
                      </p>
                    </div>
                  )}
                  {exerciseCorrections.length > 0 && (
                    <div className="border-fl-border border px-4 py-4">
                      <p className="text-fl-label text-fl-muted-2 mb-2 font-mono tracking-widest uppercase">
                        {t('corrections')}
                      </p>
                      <ul className="space-y-3">
                        {exerciseCorrections.map((correction, index) => (
                          <li key={index}>
                            <p
                              lang={targetLanguageCode}
                              className={getTargetLanguageTextClass(
                                targetLanguageCode
                              )}
                            >
                              <del className="text-fl-error-fg decoration-fl-error-fg/70 line-through">
                                {correction.original}
                              </del>
                              <span className="text-fl-muted-3"> → </span>
                              <ins className="text-fl-success decoration-fl-success/70 font-semibold">
                                {correction.corrected}
                              </ins>
                            </p>
                            {correction.explanation && (
                              <p
                                lang={exercise.feedback_language ?? ''}
                                dir="auto"
                                className="text-fl-muted-2 mt-1 text-sm"
                              >
                                {correction.explanation}
                              </p>
                            )}
                          </li>
                        ))}
                      </ul>
                    </div>
                  )}
                  {exercise.explanation && (
                    <div className="border-fl-border border px-4 py-4">
                      <p className="text-fl-label text-fl-muted-2 mb-2 font-mono tracking-widest uppercase">
                        {t('explanation')}
                      </p>
                      <TargetLanguageText
                        as="p"
                        languageCode={targetLanguageCode}
                        className="text-fl-muted-1 max-w-[70ch]"
                      >
                        {exercise.explanation}
                      </TargetLanguageText>
                      {exercise.native_explanation && nativeLanguageName && (
                        <div className="border-fl-border mt-4 border-t pt-4">
                          <p className="text-fl-label text-fl-muted-3 mb-2 font-mono tracking-widest uppercase">
                            {t('savedHelp')}
                          </p>
                          <p className="text-fl-muted-1 max-w-[70ch] text-base leading-relaxed">
                            {exercise.native_explanation}
                          </p>
                        </div>
                      )}
                      {!exercise.native_explanation && nativeLanguageName && (
                        <div className="border-fl-border mt-4 border-t pt-4 text-center">
                          <button
                            type="button"
                            onClick={() =>
                              generateExerciseNativeExplanation(exercise.id)
                            }
                            disabled={
                              loadingExerciseNativeExplanationId === exercise.id
                            }
                            className="text-fl-hint text-fl-muted-3 hover:text-fl-fg font-mono text-sm transition-colors disabled:opacity-50"
                          >
                            {loadingExerciseNativeExplanationId === exercise.id
                              ? '...'
                              : exerciseNativeExplanationErrorId === exercise.id
                                ? tCommon('retry')
                                : `${t('showNativeExplanation')} ${nativeLanguageName}`}
                          </button>
                        </div>
                      )}
                    </div>
                  )}
                  {completionError && (
                    <p
                      role="alert"
                      className="text-fl-error-fg font-mono text-xs"
                    >
                      {completionError}
                    </p>
                  )}
                  <div
                    className={
                      currentExercise === exercises.length - 1 &&
                      !isReview &&
                      freemiumExhausted
                        ? 'flex flex-col items-stretch gap-4'
                        : 'flex items-center gap-4'
                    }
                  >
                    <div className="border-fl-border border px-4 py-2">
                      <span className="text-fl-label text-fl-muted-2 font-mono tracking-widest uppercase">
                        {tCommon('score')}{' '}
                      </span>
                      <span className="text-fl-fg font-mono text-sm font-bold">
                        {exercise.score !== null
                          ? Math.round((exercise.score ?? 0) * 100) + '%'
                          : 'N/A'}
                      </span>
                    </div>
                    {currentExercise < exercises.length - 1 ? (
                      <button
                        onClick={nextExercise}
                        className="border-fl-border text-fl-muted-1 hover:text-fl-fg hover:border-fl-border-2 border px-6 py-2 font-mono text-xs tracking-widest uppercase transition-colors"
                      >
                        {tCommon('next')} →
                      </button>
                    ) : isReview ? (
                      <button
                        onClick={() => router.push('/plan')}
                        className="bg-fl-accent text-fl-accent-fg hover:bg-fl-accent/90 px-6 py-2 font-mono text-sm font-bold tracking-widest uppercase transition-colors"
                      >
                        {t('backToPlan')}
                      </button>
                    ) : freemiumExhausted ? (
                      <PaywallBanner feature="lessons" compact />
                    ) : (
                      <button
                        onClick={completeLessonHandler}
                        disabled={completingLesson}
                        className="bg-fl-accent text-fl-accent-fg hover:bg-fl-accent/90 px-6 py-2 font-mono text-sm font-bold tracking-widest uppercase transition-colors disabled:cursor-not-allowed disabled:opacity-60"
                      >
                        {t('completeLesson')}
                      </button>
                    )}
                  </div>
                </div>
              )}
            </div>
          </div>
        )}

        {/* Vocabulary */}
        {(() => {
          const vocabItems = (lesson?.content?.vocabulary ??
            []) as LessonVocabularyItem[]
          if (!vocabItems.length) return null
          return (
            <div className="border-fl-border bg-fl-surface border p-5">
              <p className="text-fl-label text-fl-muted-2 mb-3 font-mono tracking-widest uppercase">
                {t('vocabulary')}
              </p>
              <div className="space-y-3">
                {vocabItems.map((item, idx) => (
                  <div key={idx} className="border-fl-border border px-4 py-3">
                    <div className="mb-2 flex flex-wrap items-start justify-between gap-3">
                      <div className="min-w-0 flex-1">
                        {item.word && (
                          <TargetLanguageText
                            as="p"
                            languageCode={targetLanguageCode}
                            className="text-fl-fg font-semibold"
                            reading={item.reading}
                          >
                            {item.word}
                          </TargetLanguageText>
                        )}
                        {item.translation && (
                          <p className="text-fl-muted-2 mt-1 text-sm">
                            {item.translation}
                          </p>
                        )}
                      </div>
                      {item.example && (
                        <AudioPlayer
                          text={item.example}
                          studyPlanId={lesson?.study_plan_id}
                          size="sm"
                        />
                      )}
                    </div>
                    {item.definition && (
                      <TargetLanguageText
                        as="p"
                        languageCode={targetLanguageCode}
                        className="text-fl-muted-1"
                      >
                        {item.definition}
                      </TargetLanguageText>
                    )}
                    {item.example && (
                      <div className="border-fl-border mt-3 border-t pt-3">
                        <TargetLanguageText
                          as="p"
                          languageCode={targetLanguageCode}
                          className="text-fl-muted-2 italic"
                        >
                          {item.example}
                        </TargetLanguageText>
                        {item.example_translation && (
                          <p className="text-fl-hint text-fl-muted-3 mt-1 text-sm">
                            {item.example_translation}
                          </p>
                        )}
                      </div>
                    )}
                    {item.note && (
                      <p className="text-fl-hint text-fl-muted-3 mt-3 text-sm">
                        {item.note}
                      </p>
                    )}
                  </div>
                ))}
              </div>
            </div>
          )
        })()}

        {/* Related Grammar */}
        {(() => {
          const grammarRefs = (lesson?.content?.grammar_refs ?? []) as string[]
          if (!grammarRefs.length) return null
          return (
            <div className="border-fl-border bg-fl-surface border p-5">
              <p className="text-fl-label text-fl-muted-2 mb-3 font-mono tracking-widest uppercase">
                {t('relatedGrammar')}
              </p>
              <div className="flex flex-wrap gap-2">
                {grammarRefs.map((slug) => {
                  const topic = grammarTopics.find((t) => t.slug === slug)
                  if (!topic) return null
                  return (
                    <Link
                      key={slug}
                      href={`/grammar/${slug}`}
                      className="border-fl-border text-fl-label text-fl-muted-2 hover:border-fl-border-2 hover:text-fl-fg border px-3 py-1.5 font-mono tracking-widest uppercase transition-colors"
                    >
                      ● {topic.title}
                    </Link>
                  )
                })}
              </div>
            </div>
          )
        })()}
      </div>

      <ConfirmDialog
        open={showExitConfirm}
        title={t('exitConfirmTitle')}
        message={t('exitConfirmMessage')}
        confirmLabel={t('exit')}
        danger
        onConfirm={() => router.push('/dashboard')}
        onCancel={() => setShowExitConfirm(false)}
      />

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
    </>
  )
}
