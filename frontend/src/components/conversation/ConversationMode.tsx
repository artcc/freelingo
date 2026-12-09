'use client'

import { useEffect, useRef, useState, useCallback, useMemo } from 'react'
import { useMicVAD } from '@ricky0123/vad-react'
import { useRouter } from 'next/navigation'
import { useLocale, useTranslations } from 'next-intl'
import { TargetLanguageText } from '@/components/TargetLanguageText'
import { useAuthStore, isSubscribed, needsPaymentRecovery } from '@/store/auth'
import { resolveVadRedemptionMs } from '@/lib/conversation-vad'
import { formatVoiceDuration } from '@/lib/voice-duration'
import { onVoiceQuotaReset } from '@/lib/voice-quota'
import { useConfigStore } from '@/store/config'
import { useFreemiumStore } from '@/store/freemium'
import { PaywallBanner } from '@/components/billing/PaywallBanner'
import { FreemiumQuotaBanner } from '@/components/billing/FreemiumQuotaBanner'
import { PremiumResultOffer } from '@/components/billing/PremiumResultOffer'
import { SubscriptionPlanButtons } from '@/components/billing/SubscriptionPlanButtons'
import { useTrialStatus } from '@/hooks/useTrialStatus'
import { accessTokenExpiresSoon, apiFetch, requestAccessToken } from '@/lib/api'
import {
  getFreemiumAccessFailure,
  useFreemiumAccessRecovery,
} from '@/lib/freemium-access'
import { resolveConfiguredTtsVoice } from '@/lib/tts-voice'
import { float32ToWav, createAudioQueue, type AudioQueue } from '@/lib/audio'
import { getLogger, silentLogger } from '@/lib/logger'
import { mapUser } from '@/lib/mappers'
import {
  buildConversationWsUrl,
  type WsMessage,
  type ChatContextItem,
  type SessionEndMessage,
  type SessionWarningMessage,
} from '@/lib/conversation-ws'
import StatusIndicator, { type ConvStatus } from './StatusIndicator'
import TranscriptBubble from './TranscriptBubble'
import SessionTimeoutBanner from './SessionTimeoutBanner'
import FreeVoiceBalance from './FreeVoiceBalance'
import MicButton from './MicButton'
import { WordTooltip, useWordSave } from '@/components/ui/WordTooltip'
import { type QuotaStatus } from '@/types/api'
import {
  ReviewPrompt,
  getReviewPromptDismissal,
} from '@/components/reviews/ReviewPrompt'
import { shouldShowVoiceReviewPrompt } from '@/lib/review-prompt-triggers'
import { MemorySavedToast } from '@/components/memory/MemorySavedToast'
import { useTransientToast } from '@/hooks/useTransientToast'
import LinguAvatar from '@/components/lingu/LinguAvatar'

interface TranscriptEntry {
  id: number
  role: 'user' | 'assistant'
  text: string
}

interface SessionOwner {
  attempt: number
  sessionVersion: number
  userId: number | undefined
}

function sessionEndMessageKey(message: SessionEndMessage | null) {
  if (message?.reason === 'inactivity') return 'sessionEndedInactive'
  if (message?.reason !== 'max_duration') return 'sessionEnded'
  if (
    message.limit === 'daily' ||
    message.limit === 'weekly' ||
    message.limit === 'freemium'
  )
    return 'sessionEndedBalance'
  return 'sessionEndedDuration'
}

function QuotaBar({
  label,
  used,
  limit,
  unlimited,
}: {
  label: string
  used: number
  limit: number
  unlimited: boolean
}) {
  const pct =
    unlimited || limit === 0
      ? null
      : Math.min(100, Math.round((used / limit) * 100))
  const exceeded = !unlimited && limit > 0 && used >= limit
  return (
    <div className="flex items-center gap-3">
      <span className="text-fl-hint text-fl-muted-4 w-36 shrink-0 font-mono tracking-widest uppercase">
        {label}
      </span>
      {unlimited ? (
        <span className="text-fl-hint text-fl-muted-2 font-mono">∞</span>
      ) : (
        <>
          <div className="bg-fl-surface-2 h-1 flex-1 overflow-hidden">
            <div
              className={`h-full transition-all ${exceeded ? 'bg-fl-error' : 'bg-fl-accent'}`}
              style={{ width: `${pct}%` }}
            />
          </div>
          <span
            className={`text-fl-hint font-mono tabular-nums ${exceeded ? 'text-fl-error' : 'text-fl-muted-2'}`}
          >
            {used}&thinsp;/&thinsp;{limit}
          </span>
        </>
      )}
    </div>
  )
}

function QuotaPill({ quota }: { quota: QuotaStatus }) {
  const [open, setOpen] = useState(false)
  const t = useTranslations('conversation')
  const locale = useLocale()
  const parts: string[] = []
  const daily = quota.daily_remaining_seconds
  const weekly = quota.weekly_remaining_seconds
  let alert = daily === 0 || weekly === 0
  if (daily !== undefined) {
    parts.push(
      t('dailyBalance', {
        duration:
          daily === null
            ? t('quotaUnlimited')
            : formatVoiceDuration(daily, locale),
      })
    )
  }
  if (weekly !== undefined) {
    parts.push(
      t('weeklyBalance', {
        duration:
          weekly === null
            ? t('quotaUnlimited')
            : formatVoiceDuration(weekly, locale),
      })
    )
  }

  if (!quota.sessions_unlimited) {
    parts.push(`${quota.sessions_this_week}/${quota.sessions_limit} ses`)
    if (quota.sessions_this_week >= quota.sessions_limit) alert = true
  }

  if (daily === undefined && !quota.time_unlimited) {
    parts.push(`${quota.minutes_today}/${quota.minutes_limit} min`)
    if (quota.minutes_today >= quota.minutes_limit) alert = true
  }

  if (!quota.tokens_unlimited) {
    const kUsed = Math.round((quota.tokens_this_month ?? 0) / 1000)
    const kLimit = Math.round((quota.tokens_monthly_limit ?? 0) / 1000)
    parts.push(`${kUsed}k/${kLimit}k tok`)
    if ((quota.tokens_this_month ?? 0) >= (quota.tokens_monthly_limit ?? 0))
      alert = true
  }

  return (
    <div className="w-full">
      <button
        aria-expanded={open}
        onClick={() => setOpen((v) => !v)}
        className={`text-fl-hint flex w-full items-center justify-between border px-3 py-1.5 font-mono tracking-widest uppercase transition-colors ${
          alert
            ? 'border-fl-error/50 text-fl-error hover:border-fl-error'
            : 'border-fl-border text-fl-muted-3 hover:border-fl-border-2 hover:text-fl-muted-1'
        }`}
      >
        <span>● {parts.length ? parts.join(' · ') : '∞'}</span>
        <span className="text-fl-muted-4">{open ? '▴' : '▾'}</span>
      </button>
      {daily === 0 && (
        <p className="text-fl-muted-2 mt-1 text-xs">{t('dailyReset')}</p>
      )}
      {weekly === 0 && (
        <p className="text-fl-muted-2 mt-1 text-xs">{t('weeklyReset')}</p>
      )}

      {open && (
        <div className="border-fl-border bg-fl-surface space-y-1.5 border border-t-0 px-4 py-3">
          <QuotaBar
            label={t('quotaSessions')}
            used={quota.sessions_this_week}
            limit={quota.sessions_limit}
            unlimited={quota.sessions_unlimited}
          />
          {daily === undefined && (
            <QuotaBar
              label={t('quotaMinutes')}
              used={quota.minutes_today}
              limit={quota.minutes_limit}
              unlimited={quota.time_unlimited}
            />
          )}
          {!quota.tokens_unlimited && (
            <QuotaBar
              label={t('quotaTokens')}
              used={quota.tokens_this_month ?? 0}
              limit={quota.tokens_monthly_limit ?? 0}
              unlimited={false}
            />
          )}
        </div>
      )}
    </div>
  )
}

function TrialPremiumCta() {
  const t = useTranslations('billing')
  const tConversation = useTranslations('conversation')
  const router = useRouter()
  const user = useAuthStore((s) => s.user)

  if (needsPaymentRecovery(user))
    return <PaywallBanner feature="voice" compact />

  return (
    <div className="border-fl-border bg-fl-surface mb-4 border p-5 text-center">
      <p className="text-fl-label text-fl-muted-2 mb-2 font-mono tracking-widest uppercase">
        {tConversation('trialCtaLabel')}
      </p>
      <h2 className="text-fl-fg mb-2 font-mono text-base font-bold">
        {tConversation('trialCtaTitle')}
      </h2>
      <p className="text-fl-muted-1 mb-5 font-mono text-sm leading-relaxed">
        {tConversation('trialCtaDesc')}
      </p>
      <SubscriptionPlanButtons showPlanDetails />
      <button
        onClick={() => router.push('/plan')}
        className="text-fl-muted-4 hover:text-fl-muted-2 mt-5 w-full font-mono text-xs tracking-widest uppercase transition-colors"
      >
        {t('paywallSkip')}
      </button>
    </div>
  )
}

const ENABLE_CONVERSATION_AUDIO_DEBUG_LOGS = false
const ENABLE_CONVERSATION_BARGE_IN = false
const MIN_UTTERANCE_MS = 900
const MIN_UTTERANCE_RMS = 0.012
const INTERRUPTION_MIN_UTTERANCE_MS = 1200
const INTERRUPTION_RMS_THRESHOLD = 0.03
const BARGE_IN_STARTUP_GUARD_MS = 900
const VAD_MAX_RMS = 0.25
const VAD_POSITIVE_SPEECH_THRESHOLD = 0.3
// Allow the backend's 60-second provider budget plus transport/auth overhead.
const WARMUP_TIMEOUT_MS = 75_000
// Socket closure precedes backend usage recording; reconcile again if the first
// delayed read still overlaps cleanup. Keep retries bounded.
const QUOTA_REFRESH_DELAYS_MS = [1500, 5000]
const warmupLogger = getLogger('conversation-warmup')
const convLogger = ENABLE_CONVERSATION_AUDIO_DEBUG_LOGS
  ? getLogger('conversation-audio')
  : silentLogger

export default function ConversationMode({
  initialContext,
  autoStart,
  cefrLevel,
  targetLanguage,
  expectedPlanId,
  lessonId,
  grammarPracticeSessionId,
  situationId,
  situationStudyPlanId,
  lessonTitle,
  voiceTrialToken,
  voiceTrialDurationSeconds,
  trialMode,
  onSessionActiveChange,
  onClose,
}: {
  initialContext?: ChatContextItem[]
  autoStart?: boolean
  cefrLevel?: string | null
  targetLanguage?: string
  expectedPlanId?: number
  lessonId?: number
  grammarPracticeSessionId?: string
  situationId?: string
  situationStudyPlanId?: number
  lessonTitle?: string
  voiceTrialToken?: string
  voiceTrialDurationSeconds?: number
  trialMode?: boolean
  onSessionActiveChange?: (active: boolean) => void
  onClose?: () => void
}) {
  const t = useTranslations('conversation')
  const tCommon = useTranslations('common')
  const tPractice = useTranslations('lessonPractice')
  const tGrammarPractice = useTranslations('grammarPractice')
  const tSituations = useTranslations('situations')
  const tMaintenance = useTranslations('maintenance')
  const locale = useLocale()
  const accessToken = useAuthStore((s) => s.accessToken)
  const sessionVersion = useAuthStore((s) => s.sessionVersion)
  const user = useAuthStore((s) => s.user)
  const setUser = useAuthStore((s) => s.setUser)
  const stripeEnabled = useConfigStore((s) => s.stripeEnabled)
  const freemiumStatus = useFreemiumStore((s) => s.status)
  const hasFreemiumSnapshot = useFreemiumStore((s) => s.lastFetch > 0)
  const { freemiumTrialActive } = useTrialStatus()
  const { accessDenied, reportAccessDenied } =
    useFreemiumAccessRecovery('voice')
  const {
    accessDenied: situationAccessDenied,
    reportAccessDenied: reportSituationAccessDenied,
  } = useFreemiumAccessRecovery('situations')

  // ─── UI State ────────────────────────────────────────────────────────────
  const [status, setStatus] = useState<ConvStatus>('loading')
  const [sessionActive, setSessionActive] = useState(false)
  const [sessionEnd, setSessionEnd] = useState<SessionEndMessage | null>(null)
  const demoConsumed = user?.assessment_voice_trial_used === true
  const [resultOwner, setResultOwner] = useState<SessionOwner | null>(null)
  const regularAccessAvailable =
    !accessDenied &&
    (isSubscribed(user, stripeEnabled) ||
      freemiumTrialActive ||
      (!!freemiumStatus && freemiumStatus.voice_remaining_seconds > 0))
  const demoAccessEnded =
    trialMode && demoConsumed && !sessionActive && !regularAccessAvailable
  const voiceAccessExhausted =
    stripeEnabled &&
    !sessionActive &&
    !regularAccessAvailable &&
    (accessDenied ||
      (!!freemiumStatus &&
        freemiumStatus.voice_remaining_seconds <= 0 &&
        !(trialMode && !demoConsumed)))
  const situationsExhausted =
    situationId !== undefined &&
    stripeEnabled &&
    !sessionActive &&
    (situationAccessDenied ||
      (!isSubscribed(user, stripeEnabled) &&
        !freemiumTrialActive &&
        freemiumStatus?.situations_remaining !== undefined &&
        freemiumStatus.situations_remaining <= 0))
  const accessExhausted = voiceAccessExhausted || situationsExhausted
  const hasCompletedResult =
    status === 'ended' &&
    resultOwner?.sessionVersion === sessionVersion &&
    resultOwner?.userId === user?.id
  useEffect(() => {
    onSessionActiveChange?.(sessionActive)
  }, [onSessionActiveChange, sessionActive])
  const [transcript, setTranscript] = useState<TranscriptEntry[]>([])
  const [streamingText, setStreamingText] = useState<string | null>(null)
  const [warningDeadlines, setWarningDeadlines] = useState<
    Record<SessionWarningMessage['reason'], number | null>
  >({ inactivity: null, max_duration: null })
  const warningDeadline = Math.min(
    warningDeadlines.inactivity ?? Infinity,
    warningDeadlines.max_duration ?? Infinity
  )
  const [errorMsg, setErrorMsg] = useState<string | null>(null)
  const [userSpeaking, setUserSpeaking] = useState(false)
  const [assistantSpeaking, setAssistantSpeaking] = useState(false)
  const [assistantThinking, setAssistantThinking] = useState(false)
  const {
    visible: memoryToast,
    announcementId: memoryToastId,
    show: showMemoryToast,
  } = useTransientToast()
  const [quota, setQuota] = useState<QuotaStatus | null>(null)
  const freeVoice =
    !isSubscribed(user, stripeEnabled) && !freemiumTrialActive
      ? freemiumStatus
      : null
  const demoOffered =
    !sessionActive &&
    trialMode &&
    !!voiceTrialToken &&
    !demoConsumed &&
    !accessDenied
  let assessmentBanner: string | null = null
  if (
    demoOffered &&
    regularAccessAvailable &&
    (!freeVoice || hasFreemiumSnapshot)
  )
    assessmentBanner = t('demoSaved')
  if (
    demoOffered &&
    hasFreemiumSnapshot &&
    freeVoice?.voice_remaining_seconds === 0 &&
    voiceTrialDurationSeconds !== undefined &&
    quota?.daily_remaining_seconds !== undefined &&
    quota.weekly_remaining_seconds !== undefined &&
    (quota.sessions_unlimited ||
      quota.sessions_this_week < quota.sessions_limit) &&
    (quota.tokens_unlimited ||
      (quota.tokens_this_month ?? 0) < (quota.tokens_monthly_limit ?? 0))
  ) {
    const seconds = Math.min(
      voiceTrialDurationSeconds,
      quota.daily_remaining_seconds ?? Infinity,
      quota.weekly_remaining_seconds ?? Infinity
    )
    if (seconds > 0)
      assessmentBanner = t('demoDuration', {
        duration: formatVoiceDuration(seconds, locale),
      })
  }
  const [reviewPromptOpen, setReviewPromptOpen] = useState(false)
  const {
    selectedWord,
    tooltipPos,
    saveState,
    handleTextSelection,
    handleSaveWord,
    dismissTooltip,
  } = useWordSave(
    lessonId,
    grammarPracticeSessionId,
    situationId,
    situationStudyPlanId
  )

  // 6 random starters picked once per component mount, shown alphabetically
  const visibleStarters = useMemo(
    () =>
      (t.raw('starters') as string[])
        .sort(() => Math.random() - 0.5)
        .slice(0, 6)
        .sort((a, b) => a.localeCompare(b)),
    // eslint-disable-next-line react-hooks/exhaustive-deps
    []
  )

  // ─── Refs ─────────────────────────────────────────────────────────────────
  const wsRef = useRef<WebSocket | null>(null)
  const audioCtxRef = useRef<AudioContext | null>(null)
  const audioQueueRef = useRef<AudioQueue | null>(null)
  const transcriptIdRef = useRef(0)
  const transcriptEndRef = useRef<HTMLDivElement | null>(null)
  const activeTurnIdRef = useRef<number | null>(null)
  // Tracks whether the session ended cleanly so ws.onclose doesn't overwrite state
  const cleanEndRef = useRef(false)
  const mountedRef = useRef(true)
  const startAttemptRef = useRef(0)
  const sessionOwnerRef = useRef<SessionOwner | null>(null)
  const warmupRef = useRef<{
    controller: AbortController
    timeout?: ReturnType<typeof setTimeout>
  } | null>(null)
  const micStreamRef = useRef<MediaStream | null>(null)
  const vadOperationRef = useRef<Promise<void>>(Promise.resolve())
  const assistantSpeakingRef = useRef(false)
  const assistantTurnActiveRef = useRef(false)
  const speechStartedAtRef = useRef<number | null>(null)
  const speechEnergyRef = useRef({ sumSquares: 0, samples: 0 })
  const sessionActiveRef = useRef(false)
  const ttsChunkIndexRef = useRef(0)
  const lastAssistantAudioAtRef = useRef(0)
  const closeReasonRef = useRef<'manual' | 'route_unload' | 'unknown'>(
    'unknown'
  )
  const sessionStartedAtRef = useRef<number | null>(null)
  const sessionPracticeRef = useRef({ userSpoke: false, completed: false })
  const quotaRequestRef = useRef<AbortController | null>(null)
  const quotaRefreshTimersRef = useRef<ReturnType<typeof setTimeout>[]>([])

  const cancelQuotaRefresh = useCallback(() => {
    quotaRefreshTimersRef.current.forEach(clearTimeout)
    quotaRefreshTimersRef.current = []
    quotaRequestRef.current?.abort()
  }, [])

  const refreshQuota = useCallback(async () => {
    quotaRequestRef.current?.abort()
    const controller = new AbortController()
    quotaRequestRef.current = controller
    const owner = useAuthStore.getState()
    try {
      const response = await apiFetch('/api/auth/quota', {
        signal: controller.signal,
      })
      if (!response.ok) return
      const data: QuotaStatus | null = await response.json()
      const auth = useAuthStore.getState()
      if (
        data &&
        mountedRef.current &&
        !controller.signal.aborted &&
        auth.sessionVersion === owner.sessionVersion &&
        auth.user?.id === owner.user?.id
      ) {
        setQuota(data)
      }
    } catch {
      // Non-fatal; access checks remain authoritative.
    } finally {
      if (quotaRequestRef.current === controller) {
        quotaRequestRef.current = null
      }
    }
  }, [])

  const refreshFreemium = useCallback(() => {
    if (useConfigStore.getState().stripeEnabled) {
      void useFreemiumStore.getState().fetchStatus(true)
    }
  }, [])

  useEffect(() => {
    void refreshQuota()
    const stopWatching = onVoiceQuotaReset(() => {
      setQuota(null)
      void refreshQuota()
    })
    return () => {
      stopWatching()
      cancelQuotaRefresh()
    }
  }, [refreshQuota, cancelQuotaRefresh, sessionVersion, user?.id])

  const isCurrentSession = useCallback((owner: SessionOwner | null) => {
    const auth = useAuthStore.getState()
    return (
      owner !== null &&
      mountedRef.current &&
      sessionOwnerRef.current === owner &&
      startAttemptRef.current === owner.attempt &&
      auth.sessionVersion === owner.sessionVersion &&
      auth.user?.id === owner.userId
    )
  }, [])

  useEffect(() => {
    assistantSpeakingRef.current = assistantSpeaking
  }, [assistantSpeaking])

  const isLikelySpeech = useCallback(
    (
      audio: Float32Array,
      minUtteranceMs = MIN_UTTERANCE_MS
    ): { isSpeech: boolean; rms: number; durationMs: number } => {
      const samples = audio.length
      if (samples === 0) {
        return { isSpeech: false, rms: 0, durationMs: 0 }
      }
      const startedAt = speechStartedAtRef.current
      const durationMs = (samples / 16000) * 1000
      if (startedAt === null || durationMs < minUtteranceMs) {
        return { isSpeech: false, rms: 0, durationMs }
      }
      const speechEnergy = speechEnergyRef.current
      const rms = speechEnergy.samples
        ? Math.sqrt(speechEnergy.sumSquares / speechEnergy.samples)
        : 0
      const cappedRms = Number.isFinite(rms) ? Math.min(rms, VAD_MAX_RMS) : 0
      return {
        isSpeech: cappedRms >= MIN_UTTERANCE_RMS,
        rms: cappedRms,
        durationMs,
      }
    },
    []
  )

  // ─── VAD ──────────────────────────────────────────────────────────────────
  // MicVAD.new() loads the ONNX model but does NOT request mic permission yet.
  // Acquire permission before entering VAD: a rejected first getStream leaves
  // the installed MicVAD permanently errored. Both start paths reuse our stream.
  const getMicStream = useCallback(async () => {
    const stream = micStreamRef.current
    if (!stream) throw new Error('No active microphone stream')
    return stream
  }, [])
  const vad = useMicVAD({
    baseAssetPath: '/vad/',
    onnxWASMBasePath: '/vad/',
    model: 'v5',
    startOnLoad: false,
    getStream: getMicStream,
    resumeStream: getMicStream,
    positiveSpeechThreshold: VAD_POSITIVE_SPEECH_THRESHOLD,
    redemptionMs: resolveVadRedemptionMs(
      user?.conversation_speech_pause,
      cefrLevel
    ),
    ortConfig: (ort) => {
      // Single-threaded ONNX — no SharedArrayBuffer / COOP headers required
      ort.env.wasm.numThreads = 1
    },
    onFrameProcessed: (probabilities, frame) => {
      if (
        !isCurrentSession(sessionOwnerRef.current) ||
        !(probabilities.isSpeech >= VAD_POSITIVE_SPEECH_THRESHOLD)
      )
        return
      // VAD emits this before onSpeechStart. Keep the triggering frame's energy,
      // but exclude padding and non-speech frames from the volume measurement.
      const energy = speechEnergyRef.current
      for (const sample of frame) energy.sumSquares += sample * sample
      energy.samples += frame.length
    },
    onSpeechStart: () => {
      if (!isCurrentSession(sessionOwnerRef.current)) return
      convLogger.info('vad speech start', {
        assistantSpeaking: assistantSpeakingRef.current,
      })
      speechStartedAtRef.current = performance.now()
      setUserSpeaking(true)
      if (!assistantTurnActiveRef.current) setAssistantThinking(false)
    },
    onVADMisfire: () => {
      if (!isCurrentSession(sessionOwnerRef.current)) return
      speechStartedAtRef.current = null
      speechEnergyRef.current = { sumSquares: 0, samples: 0 }
      if (mountedRef.current) setUserSpeaking(false)
    },
    onSpeechEnd: (audio: Float32Array) => {
      if (!isCurrentSession(sessionOwnerRef.current)) return
      const minUtteranceMs = assistantTurnActiveRef.current
        ? INTERRUPTION_MIN_UTTERANCE_MS
        : MIN_UTTERANCE_MS
      const speech = isLikelySpeech(audio, minUtteranceMs)
      const isSpeech = speech.isSpeech
      convLogger.info('vad speech end', {
        isSpeech,
        rms: speech.rms,
        durationMs: Math.round(speech.durationMs),
        sessionActive: sessionActiveRef.current,
        assistantSpeaking: assistantSpeakingRef.current,
        assistantTurnActive: assistantTurnActiveRef.current,
      })
      speechStartedAtRef.current = null
      speechEnergyRef.current = { sumSquares: 0, samples: 0 }
      if (!isSpeech) {
        setUserSpeaking(false)
        return
      }
      setUserSpeaking(false)

      // Ignore accidental detections when the session ended.
      if (!sessionActiveRef.current) {
        return
      }

      // Never interrupt the tutor turn. While the backend is generating or
      // sending chunked audio, any detected speech is ignored to avoid lost
      // responses from VAD false positives or accidental overlap.
      if (assistantTurnActiveRef.current) {
        convLogger.warn('ignored user speech while assistant turn is active', {
          rms: speech.rms,
          durationMs: Math.round(speech.durationMs),
          assistantSpeaking: assistantSpeakingRef.current,
        })
        return
      }

      // If the assistant is speaking, avoid false positive interruptions
      // from playback leakage / room noise. Kept as a defensive guard for any
      // state race before assistantTurnActiveRef is updated.
      if (
        assistantSpeakingRef.current &&
        speech.rms < INTERRUPTION_RMS_THRESHOLD
      ) {
        convLogger.warn('ignored speech while assistant was speaking', {
          rms: speech.rms,
          lastAssistantAudioMsAgo:
            performance.now() - lastAssistantAudioAtRef.current,
        })
        return
      }

      const sinceLastAssistantAudioMs =
        performance.now() - lastAssistantAudioAtRef.current
      const wasAssistantSpeaking = assistantSpeakingRef.current

      if (wasAssistantSpeaking && !ENABLE_CONVERSATION_BARGE_IN) {
        convLogger.warn('ignored user speech while assistant audio is active', {
          rms: speech.rms,
          durationMs: Math.round(speech.durationMs),
          sinceLastAssistantAudioMs: Math.round(sinceLastAssistantAudioMs),
        })
        return
      }

      if (
        wasAssistantSpeaking &&
        sinceLastAssistantAudioMs < BARGE_IN_STARTUP_GUARD_MS
      ) {
        convLogger.warn('ignored speech early in assistant playback window', {
          rms: speech.rms,
          sinceLastAssistantAudioMs: Math.round(sinceLastAssistantAudioMs),
        })
        return
      }

      if (wasAssistantSpeaking) {
        if (wsRef.current && wsRef.current.readyState === WebSocket.OPEN) {
          convLogger.info('sending interrupt at speech end', {
            rms: speech.rms,
            durationMs: Math.round(speech.durationMs),
            sinceLastAssistantAudioMs: Math.round(sinceLastAssistantAudioMs),
          })
          wsRef.current.send(JSON.stringify({ type: 'interrupt' }))
          setAssistantSpeaking(false)
        }
      }

      // Barge-in: cancel in-progress TTS playback only when assistant is speaking.
      if (assistantSpeakingRef.current && audioQueueRef.current) {
        convLogger.info('processing barge-in speech', {
          rms: speech.rms,
          sinceLastAssistantAudioMs: Math.round(sinceLastAssistantAudioMs),
        })
        audioQueueRef.current.cancel()
        setAssistantSpeaking(false)
      }

      const ws = wsRef.current
      if (ws && ws.readyState === WebSocket.OPEN) {
        assistantTurnActiveRef.current = true
        try {
          const wav = float32ToWav(audio, 16000)
          convLogger.info('sent user utterance to backend', {
            bytes: wav.byteLength,
            assistantSpeaking: assistantSpeakingRef.current,
          })
          ws.send(wav)
          setAssistantThinking(true)
          setErrorMsg(null)
          setStatus('live')
        } catch {
          assistantTurnActiveRef.current = false
          setErrorMsg(t('errorConnection'))
          setStatus('error')
          finalizeSession()
        }
      }
    },
  })
  const pauseVadRef = useRef(vad.pause)
  useEffect(() => {
    pauseVadRef.current = vad.pause
  }, [vad.pause])

  const profileRequestRef = useRef<AbortController | null>(null)
  const refreshCurrentUser = useCallback(async () => {
    profileRequestRef.current?.abort()
    const controller = new AbortController()
    profileRequestRef.current = controller
    const { sessionVersion, marketingEmailRevision } = useAuthStore.getState()
    try {
      const res = await apiFetch('/api/auth/me', { signal: controller.signal })
      if (!res.ok) return
      const data = await res.json()
      if (
        controller.signal.aborted ||
        !mountedRef.current ||
        useAuthStore.getState().sessionVersion !== sessionVersion
      )
        return
      setUser(mapUser(data, useAuthStore.getState().user), marketingEmailRevision)
    } catch {
      // Non-fatal: the backend remains authoritative and the next /me refresh will sync state.
    }
  }, [setUser])

  // Transition from loading → ready when VAD finishes initialising
  useEffect(() => {
    if (vad.loading) return
    if (vad.errored) {
      const errMsg = typeof vad.errored === 'string' ? vad.errored : ''
      const isPermission =
        errMsg.includes('NotAllowedError') ||
        errMsg.includes('PermissionDeniedError')
      setErrorMsg(isPermission ? t('errorMic') : t('errorVadInit'))
      setStatus('error')
      return
    }
    if (status === 'loading') setStatus('ready')
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [vad.loading, vad.errored])

  const finalizeSession = useCallback(
    (reason: 'manual' | 'route_unload' | 'unknown' = 'unknown') => {
      if (
        !sessionActiveRef.current &&
        !wsRef.current &&
        !micStreamRef.current &&
        !audioCtxRef.current &&
        !warmupRef.current
      )
        return
      const owner = sessionOwnerRef.current
      const hadSocket = wsRef.current !== null
      cancelQuotaRefresh()
      closeReasonRef.current = reason
      startAttemptRef.current++
      const closedAttempt = startAttemptRef.current
      sessionOwnerRef.current = null
      if (warmupRef.current) {
        clearTimeout(warmupRef.current.timeout)
        warmupRef.current.controller.abort()
        warmupRef.current = null
      }
      sessionActiveRef.current = false
      activeTurnIdRef.current = null
      assistantTurnActiveRef.current = false
      assistantSpeakingRef.current = false
      speechStartedAtRef.current = null
      speechEnergyRef.current = { sumSquares: 0, samples: 0 }
      const ws = wsRef.current
      wsRef.current = null
      if (ws) {
        ws.onopen = ws.onmessage = ws.onerror = ws.onclose = null
        try {
          if (ws.readyState === WebSocket.OPEN) {
            ws.send(
              JSON.stringify({
                type: 'client_event',
                event: 'session_close_request',
                reason,
              })
            )
          }
        } catch {
          // A closing transport must not prevent local resource cleanup.
        }
        try {
          ws.close()
        } catch {
          // Continue releasing the microphone even if closing the WS fails.
        }
      }
      micStreamRef.current?.getTracks().forEach((track) => track.stop())
      micStreamRef.current = null
      vadOperationRef.current = vadOperationRef.current
        .then(() => pauseVadRef.current())
        .catch(() => {})
      audioQueueRef.current?.cancel()
      audioQueueRef.current = null
      if (audioCtxRef.current) {
        void audioCtxRef.current.close().catch(() => {})
        audioCtxRef.current = null
      }
      if (mountedRef.current) {
        setAssistantSpeaking(false)
        setAssistantThinking(false)
        setUserSpeaking(false)
        setStreamingText(null)
        setWarningDeadlines({ inactivity: null, max_duration: null })
        setSessionActive(false)
        dismissTooltip()
      }
      const auth = useAuthStore.getState()
      if (
        mountedRef.current &&
        hadSocket &&
        owner &&
        reason !== 'route_unload' &&
        auth.sessionVersion === owner.sessionVersion &&
        auth.user?.id === owner.userId
      ) {
        quotaRefreshTimersRef.current = QUOTA_REFRESH_DELAYS_MS.map((delay) =>
          setTimeout(() => {
            const auth = useAuthStore.getState()
            if (
              !mountedRef.current ||
              startAttemptRef.current !== closedAttempt ||
              auth.sessionVersion !== owner.sessionVersion ||
              auth.user?.id !== owner.userId
            )
              return
            void refreshQuota()
            refreshFreemium()
          }, delay)
        )
      }
    },
    [dismissTooltip, cancelQuotaRefresh, refreshQuota, refreshFreemium]
  )

  // Auto-scroll transcript to bottom. Any transcript mutation moves the bubbles,
  // so a word tooltip anchored to old viewport coordinates is dropped with it.
  useEffect(() => {
    transcriptEndRef.current?.scrollIntoView({ behavior: 'smooth' })
    dismissTooltip()
  }, [transcript, streamingText, dismissTooltip])

  // ─── Auto-start when opened as overlay from chat ────────────────────────
  const pendingAutoStartRef = useRef(false)

  useEffect(
    () =>
      useAuthStore.subscribe((auth, previous) => {
        if (
          auth.sessionVersion === previous.sessionVersion &&
          auth.user?.id === previous.user?.id
        )
          return
        cancelQuotaRefresh()
        pendingAutoStartRef.current = false
        setQuota(null)
        const owner = sessionOwnerRef.current
        if (owner && !isCurrentSession(owner)) {
          cleanEndRef.current = true
          finalizeSession()
        }
        sessionStartedAtRef.current = null
        sessionPracticeRef.current = { userSpoke: false, completed: false }
        if (mountedRef.current) {
          setTranscript([])
          setErrorMsg(null)
          setQuota(null)
          setReviewPromptOpen(false)
          setResultOwner(null)
          setSessionEnd(null)
          setStatus('ready')
        }
      }),
    [finalizeSession, isCurrentSession, cancelQuotaRefresh]
  )

  useEffect(() => {
    if (autoStart && !sessionActive) {
      pendingAutoStartRef.current = true
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [autoStart])

  useEffect(() => {
    if (
      pendingAutoStartRef.current &&
      !vad.loading &&
      !vad.errored &&
      !!accessToken &&
      !sessionActive
    ) {
      pendingAutoStartRef.current = false
      void handleStart()
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [vad.loading, vad.errored, accessToken])

  // ─── WebSocket ────────────────────────────────────────────────────────────
  const connectWs = useCallback(
    async function openSocket(
      owner: SessionOwner,
      context?: ChatContextItem[],
      voice?: string,
      retryHandshake = true
    ) {
      if (!isCurrentSession(owner)) return
      const failConnection = (message: string) => {
        setErrorMsg(message)
        setStatus('error')
        finalizeSession()
      }
      const token = useAuthStore.getState().accessToken
      if (!token) {
        failConnection(t('errorUnauthorized'))
        return
      }
      let ws: WebSocket
      let expiringAtIssue: string | undefined
      try {
        if (accessTokenExpiresSoon(token)) {
          const renewed = await requestAccessToken(AbortSignal.timeout(30_000))
          if (!isCurrentSession(owner)) return
          const auth = useAuthStore.getState()
          if (auth.accessToken === token) auth.setTokens(renewed)
          // A freshly issued token can already look expired on a fast client clock.
          if (accessTokenExpiresSoon(renewed)) expiringAtIssue = renewed
        }
        if (!isCurrentSession(owner)) return
        convLogger.info('opening conversation websocket')
        ws = new WebSocket(buildConversationWsUrl())
      } catch {
        if (isCurrentSession(owner)) failConnection(t('errorConnection'))
        return
      }
      ws.binaryType = 'arraybuffer'
      wsRef.current = ws
      const isCurrent = () => isCurrentSession(owner) && wsRef.current === ws
      let situationStarted = false
      let situationUsageRefreshed = false

      ws.onopen = () => {
        if (!isCurrent()) return
        const token = useAuthStore.getState().accessToken
        if (!token) {
          failConnection(t('errorUnauthorized'))
          return
        }
        if (
          retryHandshake &&
          token !== expiringAtIssue &&
          accessTokenExpiresSoon(token)
        ) {
          // Refresh outside the server's first-frame deadline if the handshake ran long.
          wsRef.current = null
          ws.close()
          void openSocket(owner, context, voice, false)
          return
        }
        const authPayload: Record<string, unknown> = { type: 'auth', token }
        if (expectedPlanId !== undefined)
          authPayload.expected_plan_id = expectedPlanId
        if (voice) authPayload.voice = voice
        if (context?.length && situationId === undefined)
          authPayload.context = context
        if (targetLanguage) authPayload.target_language = targetLanguage
        if (voiceTrialToken) authPayload.voice_trial_token = voiceTrialToken
        if (lessonId !== undefined) authPayload.lesson_id = lessonId
        if (grammarPracticeSessionId !== undefined)
          authPayload.grammar_practice_session_id = grammarPracticeSessionId
        if (situationId !== undefined && situationStudyPlanId !== undefined) {
          authPayload.situation_id = situationId
          authPayload.situation_study_plan_id = situationStudyPlanId
        }
        try {
          ws.send(JSON.stringify(authPayload))
        } catch {
          failConnection(t('errorConnection'))
          return
        }
        sessionStartedAtRef.current = Date.now()
        convLogger.info('ws auth sent', {
          hasContext: !!context?.length,
          targetLanguage: targetLanguage ?? null,
        })
        setStatus('live')
      }

      const handleAudioChunk = (arrayBuffer: ArrayBuffer): void => {
        if (!isCurrent()) return
        const chunkId = ++ttsChunkIndexRef.current
        convLogger.warn('playback chunk received', {
          chunkId,
          bytes: arrayBuffer.byteLength,
        })
        lastAssistantAudioAtRef.current = performance.now()
        assistantTurnActiveRef.current = true
        setAssistantThinking(true)
        if (!audioQueueRef.current) {
          convLogger.warn('audio queue missing for playback')
          setAssistantSpeaking(false)
          return
        }
        assistantSpeakingRef.current = true
        setAssistantSpeaking(true)
        void audioQueueRef.current.enqueue(arrayBuffer).catch((error) => {
          if (!isCurrent()) return
          convLogger.error('audio queue enqueue failed', {
            chunkId,
            error: error instanceof Error ? error.message : String(error),
          })
          setAssistantSpeaking(false)
        })
      }

      ws.onmessage = (event) => {
        if (!isCurrent()) return
        // Binary → TTS audio chunk
        if (event.data instanceof ArrayBuffer) {
          handleAudioChunk(event.data)
          return
        }
        if (event.data instanceof Blob) {
          void event.data
            .arrayBuffer()
            .then((arrayBuffer) => handleAudioChunk(arrayBuffer))
            .catch(() => {})
          return
        }

        // Text → JSON control message
        try {
          const msg = JSON.parse(event.data as string) as WsMessage
          // Admission precedes quota recording. The next pipeline frame arrives
          // after recording, so an immediate read on admission would race it.
          if (
            situationStarted &&
            !situationUsageRefreshed &&
            (msg.type === 'status' || msg.type === 'transcript')
          ) {
            situationUsageRefreshed = true
            refreshFreemium()
          }
          convLogger.debug('ws text message', { type: msg.type })
          if ('turn_id' in msg && msg.turn_id !== undefined) {
            activeTurnIdRef.current = msg.turn_id
          }

          switch (msg.type) {
            case 'situation_started':
              if (situationId !== undefined) situationStarted = true
              break
            case 'transcript':
              if (msg.role === 'user') {
                if (msg.text.trim()) sessionPracticeRef.current.userSpoke = true
                // STT result — always final
                setAssistantThinking(true)
                setTranscript((prev) => [
                  ...prev,
                  {
                    id: transcriptIdRef.current++,
                    role: 'user',
                    text: msg.text,
                  },
                ])
              } else {
                assistantTurnActiveRef.current = true
                setAssistantThinking(true)
                // LLM token stream
                if (msg.final) {
                  if (sessionPracticeRef.current.userSpoke && msg.text.trim())
                    sessionPracticeRef.current.completed = true
                  setStreamingText(null)
                  setTranscript((prev) => [
                    ...prev,
                    {
                      id: transcriptIdRef.current++,
                      role: 'assistant',
                      text: msg.text,
                    },
                  ])
                } else {
                  setStreamingText(msg.text)
                }
              }
              break

            case 'turn_complete':
              assistantTurnActiveRef.current = false
              setAssistantThinking(false)
              break

            case 'barge_in':
              convLogger.warn('barge_in message from backend')
              audioQueueRef.current?.cancel()
              setAssistantThinking(false)
              setAssistantSpeaking(false)
              setStreamingText(null)
              break

            case 'session_warning':
              convLogger.debug('session warning', {
                remainingSeconds: msg.remaining_seconds,
              })
              if (
                msg.reason === 'inactivity' ||
                msg.reason === 'max_duration'
              ) {
                const deadline = Date.now() + msg.remaining_seconds * 1000
                setWarningDeadlines((previous) => ({
                  ...previous,
                  [msg.reason]: deadline,
                }))
              }
              break

            case 'status':
              setStatus('live')
              convLogger.debug('status update', { value: msg.value })
              if (msg.value === 'transcribing') {
                // The backend resets inactivity when it receives this utterance.
                setWarningDeadlines((previous) => ({
                  ...previous,
                  inactivity: null,
                }))
                assistantTurnActiveRef.current = true
                setAssistantThinking(true)
                setAssistantSpeaking(false)
              } else if (msg.value === 'speaking') {
                setAssistantThinking(false)
                setAssistantSpeaking(true)
              } else if (msg.value === 'thinking') {
                assistantTurnActiveRef.current = true
                setAssistantThinking(true)
              } else if (msg.value === 'listening') {
                assistantTurnActiveRef.current = false
                setAssistantThinking(false)
              }
              break

            case 'session_end':
              setSessionEnd(msg)
              setErrorMsg(null)
              cleanEndRef.current = true
              assistantTurnActiveRef.current = false
              if (sessionPracticeRef.current.completed) setResultOwner(owner)
              finalizeSession()
              convLogger.info('session end received', { reason: msg.reason })
              setStatus('ended')
              if (trialMode) void refreshCurrentUser()
              break

            case 'error': {
              convLogger.error('ws error message', {
                code: msg.code,
                message: msg.message,
              })
              const errorMessages: Record<string, string> = {
                auth_failed: t('errorUnauthorized'),
                services_disabled: t('errorServicesDisabled'),
                maintenance_mode: tMaintenance('description'),
                quota_exceeded_sessions: t('quotaExceededSessions'),
                quota_exceeded_time: `${t('quotaExceededTime')} ${t('dailyReset')}`,
                quota_exceeded_weekly_minutes: `${t('quotaExceededWeekly')} ${t('weeklyReset')}`,
                quota_exceeded_tokens: t('quotaExceededTokens'),
                no_active_plan: tCommon('noActivePlan'),
                lesson_practice_unavailable: tPractice('unavailable'),
                grammar_practice_unavailable:
                  tGrammarPractice('voiceUnavailable'),
                situation_unavailable: tSituations('unavailable'),
                study_context_changed: tSituations('contextChanged'),
                stt_failed: t('errorTranscription'),
                llm_failed: t('errorResponse'),
                tts_failed: t('errorSpeech'),
              }
              const accessFeature =
                situationId !== undefined && msg.feature === 'situations'
                  ? 'situations'
                  : 'voice'
              const accessFailure =
                msg.code === 'subscription_required'
                  ? getFreemiumAccessFailure(
                      402,
                      { detail: msg },
                      accessFeature
                    )
                  : null
              if (msg.code === 'subscription_required') {
                if (accessFailure === 'exhausted') {
                  if (accessFeature === 'situations')
                    reportSituationAccessDenied()
                  else reportAccessDenied()
                } else refreshFreemium()
              }
              setErrorMsg(
                accessFailure === 'exhausted'
                  ? null
                  : (errorMessages[msg.code] ?? tCommon('errorMessage'))
              )
              setStatus('error')
              assistantTurnActiveRef.current = false
              if (
                ['stt_failed', 'llm_failed', 'tts_failed'].includes(msg.code)
              ) {
                setStatus('live')
                audioQueueRef.current?.cancel()
                assistantSpeakingRef.current = false
                setAssistantThinking(false)
                setAssistantSpeaking(false)
                setStreamingText(null)
              } else {
                cleanEndRef.current = true
                finalizeSession()
              }
              break
            }

            case 'memory_updated':
              showMemoryToast()
              break
          }
        } catch {
          // Non-JSON (shouldn't happen for text frames) — ignore
        }
      }

      ws.onerror = () => {
        if (!isCurrent()) return
        if (!cleanEndRef.current) {
          convLogger.error('ws onerror')
          setErrorMsg(t('errorConnection'))
          setStatus('error')
          finalizeSession()
        }
      }

      ws.onclose = (ev) => {
        if (!isCurrent()) return
        convLogger.warn('ws closed', { code: ev.code, reason: ev.reason })
        if (!cleanEndRef.current) {
          if (ev.code === 1008) {
            setErrorMsg(t('errorUnauthorized'))
          } else if (ev.code !== 1000) {
            setErrorMsg(t('errorConnection'))
          }
          setStatus('error')
          finalizeSession()
        }
        cleanEndRef.current = false
      }
    },
    [
      t,
      tCommon,
      tPractice,
      tGrammarPractice,
      tSituations,
      tMaintenance,
      targetLanguage,
      expectedPlanId,
      lessonId,
      grammarPracticeSessionId,
      situationId,
      situationStudyPlanId,
      voiceTrialToken,
      trialMode,
      refreshCurrentUser,
      finalizeSession,
      isCurrentSession,
      showMemoryToast,
      refreshFreemium,
      reportAccessDenied,
      reportSituationAccessDenied,
    ]
  )

  // ─── Session lifecycle ────────────────────────────────────────────────────
  async function handleStart(topicContext?: ChatContextItem[]) {
    const auth = useAuthStore.getState()
    if (
      !auth.accessToken ||
      auth.sessionVersion !== sessionVersion ||
      auth.user?.id !== user?.id ||
      vad.loading ||
      vad.errored ||
      sessionActiveRef.current ||
      sessionActive ||
      status === 'warming' ||
      status === 'connecting' ||
      status === 'live' ||
      accessExhausted ||
      demoAccessEnded
    )
      return

    cancelQuotaRefresh()
    const owner: SessionOwner = {
      attempt: ++startAttemptRef.current,
      sessionVersion: auth.sessionVersion,
      userId: auth.user?.id,
    }
    sessionOwnerRef.current = owner
    sessionPracticeRef.current = { userSpoke: false, completed: false }
    setResultOwner(null)
    setSessionEnd(null)
    setReviewPromptOpen(false)
    const isCurrent = () => isCurrentSession(owner)
    sessionActiveRef.current = true

    // AudioContext MUST be created during a user-gesture (this click handler)
    let ctx: AudioContext
    try {
      ctx = new AudioContext()
    } catch {
      setErrorMsg(t('errorConnection'))
      setStatus('error')
      finalizeSession()
      return
    }
    audioCtxRef.current = ctx
    try {
      if (ctx.state === 'suspended') {
        await ctx.resume()
      }
    } catch (error) {
      if (!isCurrent()) return
      convLogger.warn('audio context resume failed', { error })
    }
    if (!isCurrent()) return
    audioQueueRef.current = createAudioQueue(ctx, () => {
      if (!isCurrent()) return
      assistantSpeakingRef.current = false
      setAssistantSpeaking(false)
    })

    cleanEndRef.current = false
    setStatus('connecting')
    setSessionActive(true)
    setAssistantSpeaking(false)
    setAssistantThinking(false)
    setTranscript([])
    setStreamingText(null)
    dismissTooltip()
    setWarningDeadlines({ inactivity: null, max_duration: null })
    setErrorMsg(null)
    setUserSpeaking(false)
    setAssistantSpeaking(false)
    setAssistantThinking(false)
    activeTurnIdRef.current = null
    assistantTurnActiveRef.current = false
    speechStartedAtRef.current = null
    speechEnergyRef.current = { sumSquares: 0, samples: 0 }
    sessionStartedAtRef.current = null
    refreshQuota()

    // Await best-effort TTS/STT preparation before opening the WebSocket.
    // Local models may need a cold start; provider health is not guaranteed.
    setStatus('warming')

    // Start mic (requests permission if not already granted)
    try {
      const stream = await navigator.mediaDevices.getUserMedia({
        audio: {
          channelCount: 1,
          echoCancellation: true,
          autoGainControl: true,
          noiseSuppression: true,
        },
      })
      if (!isCurrent()) {
        stream.getTracks().forEach((track) => track.stop())
        return
      }
      micStreamRef.current = stream
      const startVad = vadOperationRef.current.then(async () => {
        if (!isCurrent()) return
        await vad.start()
      })
      vadOperationRef.current = startVad.catch(() => {})
      await startVad
    } catch {
      if (!isCurrent()) return
      setErrorMsg(t('errorMic'))
      setStatus('error')
      finalizeSession()
      return
    }
    if (!isCurrent()) return

    const controller = new AbortController()
    let timedOut = false
    let timeout: ReturnType<typeof setTimeout> | undefined
    warmupRef.current = { controller }
    let warmupResponse: Response
    let warmupExhausted = false
    let voice: string | undefined
    try {
      voice = await resolveConfiguredTtsVoice(controller.signal)
      if (!isCurrent()) return
      // Configuration has its own deadline; preserve the full warmup budget.
      timeout = setTimeout(() => {
        timedOut = true
        controller.abort()
      }, WARMUP_TIMEOUT_MS)
      warmupRef.current = { controller, timeout }
      warmupResponse = await apiFetch('/api/conversation/warmup', {
        method: 'POST',
        signal: controller.signal,
        ...(voiceTrialToken
          ? {
              headers: { 'Content-Type': 'application/json' },
              body: JSON.stringify({ trial_token: voiceTrialToken }),
            }
          : {}),
      })
      if (warmupResponse.status === 402) {
        let body: unknown = null
        try {
          body = await warmupResponse.json()
        } catch {
          // Legacy/unstructured denials do not establish quota exhaustion.
        }
        if (controller.signal.aborted) throw controller.signal.reason
        // Keep legacy detail ambiguous; only the additive reason confirms exhaustion.
        warmupExhausted =
          body !== null &&
          typeof body === 'object' &&
          getFreemiumAccessFailure(402, { detail: body }, 'voice') ===
            'exhausted'
      }
    } catch (error) {
      if (!isCurrent()) return
      setErrorMsg(t('errorConnection'))
      warmupLogger.error(
        timedOut ? 'warmup timeout' : 'warmup request failed',
        {
          timeoutMs: WARMUP_TIMEOUT_MS,
          error: error instanceof Error ? error.message : String(error),
        }
      )
      setStatus('error')
      finalizeSession()
      return
    } finally {
      clearTimeout(timeout)
      if (warmupRef.current?.controller === controller) {
        warmupRef.current = null
      }
    }

    if (!isCurrent()) return
    if (!warmupResponse.ok) {
      setErrorMsg(
        warmupResponse.status === 402
          ? warmupExhausted
            ? null
            : tCommon('errorMessage')
          : t('errorConnection')
      )
      warmupLogger.error('warmup bad status', { status: warmupResponse.status })
      setStatus('error')
      finalizeSession()
      if (warmupResponse.status === 402) {
        if (warmupExhausted) reportAccessDenied()
        else refreshFreemium()
      }
      return
    }

    await connectWs(owner, topicContext ?? initialContext, voice)
  }

  function handleStop() {
    const owner = sessionOwnerRef.current
    const completedPractice =
      isCurrentSession(owner) && sessionPracticeRef.current.completed
    const sessionDurationMs = sessionStartedAtRef.current
      ? Date.now() - sessionStartedAtRef.current
      : 0
    if (completedPractice) setResultOwner(owner)
    startAttemptRef.current++
    cleanEndRef.current = true
    setErrorMsg(null)
    finalizeSession('manual')
    sessionStartedAtRef.current = null
    setStatus('ended')
    if (trialMode) void refreshCurrentUser()
    if (
      completedPractice &&
      shouldShowVoiceReviewPrompt(getReviewPromptDismissal(), sessionDurationMs)
    ) {
      setReviewPromptOpen(true)
    }
  }

  // Cleanup on unmount
  /* eslint-disable react-hooks/exhaustive-deps */
  useEffect(() => {
    mountedRef.current = true
    return () => {
      mountedRef.current = false
      cancelQuotaRefresh()
      profileRequestRef.current?.abort()
      cleanEndRef.current = true
      finalizeSession('route_unload')
      sessionStartedAtRef.current = null
    }
  }, [])
  /* eslint-enable react-hooks/exhaustive-deps */

  const linguAnimation = assistantSpeaking
    ? 'hablando'
    : assistantThinking || status === 'warming' || status === 'connecting'
      ? 'pensando'
      : userSpeaking || status === 'live'
        ? 'escuchando'
        : 'reposo'

  // ─── Render ───────────────────────────────────────────────────────────────
  return (
    <div className="mx-auto flex h-full max-w-4xl flex-col overflow-hidden p-4 md:p-6">
      {/* Header */}
      <div className="border-fl-border mb-6 flex items-end justify-between border-b pb-4">
        <div>
          <p className="text-fl-label text-fl-muted-2 mb-1 font-mono tracking-widest uppercase">
            {t('subtitle')}
          </p>
          <h1 className="text-fl-fg font-mono text-2xl font-bold tracking-tight">
            {situationId !== undefined ? (
              <span lang={locale} className="font-sans">
                {lessonTitle}
              </span>
            ) : lessonTitle ? (
              <span lang={locale}>
                {tPractice.rich('title', {
                  title: lessonTitle,
                  topic: (chunks) => (
                    <TargetLanguageText languageCode={targetLanguage}>
                      {chunks}
                    </TargetLanguageText>
                  ),
                })}
              </span>
            ) : (
              t('title')
            )}
          </h1>
        </div>
        {onClose && (
          <button
            onClick={onClose}
            className="text-fl-hint text-fl-muted-2 hover:text-fl-fg font-mono tracking-widest uppercase transition-colors"
          >
            ← {tCommon('back')}
          </button>
        )}
      </div>

      {situationId !== undefined && (
        <FreemiumQuotaBanner feature="situations" className="mb-4" />
      )}

      {assessmentBanner && status !== 'ended' && status !== 'error' && (
        <div className="border-fl-accent/40 bg-fl-surface text-fl-muted-1 mb-4 border px-4 py-3 text-center font-mono text-xs tracking-widest uppercase">
          {assessmentBanner}
        </div>
      )}

      <MemorySavedToast visible={memoryToast} announcementId={memoryToastId} />

      {/* Transcript area */}
      <div className="mb-4 min-h-0 flex-1 space-y-3 overflow-y-auto px-2">
        {transcript.length === 0 && !streamingText && status === 'live' && (
          <p className="text-fl-label text-fl-muted-4 py-8 text-center font-mono">
            {t('tapToStart')}
          </p>
        )}
        {(() => {
          const lastUserIdx = transcript.reduce(
            (acc, e, j) => (e.role === 'user' ? j : acc),
            -1
          )
          return transcript.map((entry, i) => (
            <TranscriptBubble
              key={entry.id}
              role={entry.role}
              text={entry.text}
              speaking={
                entry.role === 'user' && userSpeaking && i === lastUserIdx
              }
              userAvatar={user?.avatar}
              userInitial={(user?.displayName || user?.username || '?')[0]}
              languageCode={targetLanguage}
              onPointerUp={
                entry.role === 'assistant'
                  ? () =>
                      handleTextSelection(entry.text, cefrLevel ?? undefined)
                  : undefined
              }
            />
          ))
        })()}
        {streamingText !== null && (
          <TranscriptBubble
            role="assistant"
            text={streamingText}
            streaming
            speaking={assistantSpeaking}
            userAvatar={user?.avatar}
            userInitial={(user?.displayName || user?.username || '?')[0]}
            languageCode={targetLanguage}
          />
        )}
        <div ref={transcriptEndRef} />
        {status === 'ended' && (
          <div
            role="status"
            className="border-fl-border bg-fl-surface text-fl-muted-2 mb-4 border px-4 py-3 font-mono text-xs"
          >
            {t(sessionEndMessageKey(sessionEnd))}
          </div>
        )}
        {demoAccessEnded && status === 'ended' ? (
          !reviewPromptOpen && <TrialPremiumCta />
        ) : situationsExhausted ? (
          <PaywallBanner feature="situations" compact />
        ) : hasCompletedResult ? (
          <PremiumResultOffer
            feature="voice"
            blocked={reviewPromptOpen}
            accessExhausted={accessExhausted}
            className="mb-4"
          />
        ) : accessExhausted ? (
          <PaywallBanner feature="voice" compact />
        ) : null}
      </div>

      {/* Status message */}
      {errorMsg && (
        <div className="border-fl-error/40 bg-fl-surface text-fl-error mb-4 border px-4 py-3 font-mono text-xs">
          ✕ {errorMsg}
        </div>
      )}

      {/* Conversation starters — shown when idle, hidden as soon as session starts */}
      {!trialMode &&
        !accessExhausted &&
        lessonId === undefined &&
        grammarPracticeSessionId === undefined &&
        situationId === undefined &&
        !sessionActive &&
        (status === 'ready' || status === 'ended' || status === 'error') && (
          <div className="mb-4">
            <p className="text-fl-hint text-fl-muted-3 mb-3 text-center font-mono tracking-widest uppercase">
              {t('startersHint')}
            </p>
            <div className="flex flex-wrap justify-center gap-2 md:flex-col md:items-center">
              {[visibleStarters.slice(0, 3), visibleStarters.slice(3)].map(
                (row, rowIndex) => (
                  <div
                    key={rowIndex}
                    className="contents md:flex md:justify-center md:gap-2"
                  >
                    {row.map((topic) => (
                      <button
                        key={topic}
                        onClick={() =>
                          void handleStart([
                            {
                              role: 'user',
                              content: `I'd like to practise by talking about ${topic}.`,
                            },
                          ])
                        }
                        className="text-fl-muted-1 border-fl-border hover:border-fl-border-2 hover:text-fl-fg border px-3 py-2 font-mono text-xs tracking-wide transition-colors"
                      >
                        {topic}
                      </button>
                    ))}
                  </div>
                )
              )}
            </div>
          </div>
        )}

      <LinguAvatar
        animation={linguAnimation}
        className="h-[65px] w-[65px] shrink-0 md:h-[200px] md:w-[200px]"
      />

      {/* Controls */}
      <div className="flex flex-col items-center gap-4 pb-2">
        {/* Timeout warning */}
        {Number.isFinite(warningDeadline) && (
          <div className="w-full">
            <SessionTimeoutBanner deadline={warningDeadline} />
          </div>
        )}
        {freeVoice && freeVoice.voice_limit_seconds > 0 && (
          <FreeVoiceBalance
            seconds={
              voiceAccessExhausted ? 0 : freeVoice.voice_remaining_seconds
            }
          />
        )}
        {quota && <QuotaPill quota={quota} />}
        <StatusIndicator
          status={status}
          userSpeaking={userSpeaking}
          assistantSpeaking={assistantSpeaking}
          assistantThinking={assistantThinking}
        />
        {!accessExhausted && !demoAccessEnded && (
          <MicButton
            status={status}
            sessionActive={sessionActive}
            onStart={handleStart}
            onStop={handleStop}
          />
        )}
      </div>
      <ReviewPrompt
        open={reviewPromptOpen}
        onClose={() => setReviewPromptOpen(false)}
        onSubmitted={() => setReviewPromptOpen(false)}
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
    </div>
  )
}
