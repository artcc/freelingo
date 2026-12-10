'use client'

import { useState, useEffect, useCallback, useRef } from 'react'
import { useLocale, useTranslations } from 'next-intl'
import {
  ArrowLeft,
  ArrowRight,
  BookOpen,
  Check,
  Gamepad2,
  Headphones,
  Layers,
  MessageSquare,
  Mic,
  Search,
  Shuffle,
  Sparkles,
} from 'lucide-react'
import LinguAvatar, {
  type LinguAnimation,
} from '@/components/lingu/LinguAvatar'
import { AudioPlayer, type PlayerState } from '@/components/ui/AudioPlayer'
import {
  Modal,
  ModalClose,
  ModalDescription,
  ModalTitle,
} from '@/components/ui/modal'
import { TOUR_STORAGE_KEY } from '@/lib/onboarding-tour'
import { useConfigStore } from '@/store/config'
import { trackBrowserEvent } from '@/lib/analytics'

const STEPS = [
  { id: 'step1', icon: Sparkles, gesture: 'saludo' },
  { id: 'step2', icon: BookOpen },
  { id: 'step3', icon: MessageSquare, premium: true },
  { id: 'step4', icon: Layers },
  { id: 'step5', icon: Headphones, premium: true },
  { id: 'step6', icon: Gamepad2, gesture: 'animando' },
  { id: 'step7', icon: Check, gesture: 'celebracion' },
] as const

export default function OnboardingTour() {
  const t = useTranslations('tour')
  const tNav = useTranslations('nav')
  const tGames = useTranslations('games')
  const locale = useLocale()
  const stripeEnabled = useConfigStore((s) => s.stripeEnabled)
  const [visible, setVisible] = useState(false)
  const analyticsEnabled = useConfigStore((s) => s.analyticsEnabled)
  const tourRecorded = useRef(false)
  const [step, setStep] = useState(0)
  const [animation, setAnimation] = useState<LinguAnimation>('saludo')
  const [audioState, setAudioState] = useState<PlayerState>('idle')
  const visited = useRef(new Set([0]))
  const titleRef = useRef<HTMLHeadingElement>(null)

  useEffect(() => {
    try {
      setVisible(!localStorage.getItem(TOUR_STORAGE_KEY))
    } catch {
      setVisible(true)
    }
  }, [])

  const dismiss = useCallback((completed = false) => {
    try {
      localStorage.setItem(TOUR_STORAGE_KEY, '1')
    } catch {
      // The tour must remain dismissible when browser storage is unavailable.
    }
    setVisible(false)
    trackBrowserEvent(completed ? 'tour_completed' : 'tour_skipped')
  }, [])

  useEffect(() => {
    if (visible && analyticsEnabled && !tourRecorded.current)
      tourRecorded.current = trackBrowserEvent('tour_started')
  }, [visible, analyticsEnabled])

  useEffect(() => {
    titleRef.current?.focus()
  }, [step])

  const onAudioState = useCallback((state: PlayerState) => {
    setAudioState(state)
    setAnimation((current) =>
      state === 'playing'
        ? 'hablando'
        : current === 'hablando'
          ? 'reposo'
          : current
    )
  }, [])
  const onGestureFinished = useCallback(() => setAnimation('reposo'), [])

  function goTo(next: number) {
    if (next < 0 || next >= STEPS.length) return
    const destination = STEPS[next]
    const gesture = 'gesture' in destination ? destination.gesture : 'reposo'
    setAnimation(visited.current.has(next) ? 'reposo' : gesture)
    visited.current.add(next)
    setAudioState('idle')
    setStep(next)
  }

  const current = STEPS[step]
  const Icon = current.icon
  const audioUrl = `/api/tts/tour/${locale}/${current.id}`
  const examples =
    step === 2
      ? [
          { icon: MessageSquare, label: tNav('tutor') },
          { icon: Mic, label: tNav('conversation') },
        ]
      : step === 4
        ? [
            { icon: Headphones, label: tNav('listening') },
            { icon: BookOpen, label: tNav('reading') },
          ]
        : step === 5
          ? [
              { icon: Search, label: tGames('detectiveTitle') },
              { icon: Shuffle, label: tGames('sentenceOrderTitle') },
              { icon: Layers, label: tGames('vocabularyPairsTitle') },
            ]
          : []

  return (
    <Modal
      open={visible}
      onClose={() => dismiss()}
      size="tour"
      initialFocus={titleRef}
      dismissOnBackdrop
    >
      <div className="border-fl-border flex shrink-0 items-center justify-between gap-4 border-b px-5 py-4 md:px-8">
        <span className="font-code text-sm font-bold tracking-widest uppercase">
          FreeLingo
        </span>
        <div className="flex items-center gap-4">
          <span
            className="text-fl-muted-2 font-code text-xs tabular-nums"
            aria-live="polite"
          >
            {t('progress', { current: step + 1, total: STEPS.length })}
          </span>
          <ModalClose className="fl-btn-text">{t('skip')}</ModalClose>
        </div>
      </div>

      <div className="fl-modal-body">
        <div className="grid items-center gap-3 px-6 py-5 md:min-h-[390px] md:grid-cols-[240px_1fr] md:gap-8 md:px-8 md:py-8">
          <LinguAvatar animation={animation} onFinished={onGestureFinished} />
          <div className="min-w-0 space-y-4">
            <p className="text-fl-accent flex items-center gap-2 text-xs font-semibold tracking-widest uppercase">
              <Icon className="h-4 w-4 shrink-0" aria-hidden="true" />
              {t(`${current.id}.label`)}
              {stripeEnabled && 'premium' in current && (
                <span aria-label="Premium">★</span>
              )}
            </p>
            <ModalTitle
              ref={titleRef}
              tabIndex={-1}
              className="text-xl font-semibold tracking-tight outline-none md:text-2xl"
            >
              {t(`${current.id}.title`)}
            </ModalTitle>
            <div className="flex items-start gap-3">
              <ModalDescription className="text-fl-muted-1 flex-1 text-base leading-relaxed">
                {t(`${current.id}.desc`)}
              </ModalDescription>
              {visible && (
                <AudioPlayer
                  key={`${locale}:${current.id}`}
                  text={t(`${current.id}.desc`)}
                  audioUrl={audioUrl}
                  audioMethod="POST"
                  timeoutMs={75_000}
                  onStateChange={onAudioState}
                  listenLabel={t('listen')}
                  icon
                  size="md"
                />
              )}
            </div>
            {audioState === 'error' && (
              <p role="status" className="text-fl-muted-2 text-sm">
                {t('audioError')}
              </p>
            )}
            {examples.length > 0 && (
              <ul className="grid gap-2 pt-1">
                {examples.map(({ icon: ExampleIcon, label }) => (
                  <li
                    key={label}
                    className="border-fl-border bg-fl-bg text-fl-muted-1 flex items-center gap-3 border px-3 py-2.5 text-sm"
                  >
                    <ExampleIcon
                      className="h-4 w-4 shrink-0"
                      aria-hidden="true"
                    />
                    {label}
                  </li>
                ))}
              </ul>
            )}
          </div>
        </div>
      </div>

      <div className="border-fl-border flex shrink-0 items-center justify-between gap-3 border-t px-6 py-4 md:px-8">
        <button
          type="button"
          onClick={() => goTo(step - 1)}
          disabled={step === 0}
          className="fl-btn-secondary disabled:invisible"
        >
          <ArrowLeft className="h-4 w-4" aria-hidden="true" />
          {t('prev')}
        </button>
        <button
          type="button"
          onClick={() =>
            step === STEPS.length - 1 ? dismiss(true) : goTo(step + 1)
          }
          className="fl-btn-primary"
        >
          {t(step === STEPS.length - 1 ? 'done' : 'next')}
          <ArrowRight className="h-4 w-4 shrink-0" aria-hidden="true" />
        </button>
      </div>
    </Modal>
  )
}
