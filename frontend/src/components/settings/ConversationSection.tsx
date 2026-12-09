'use client'

import { useState, useEffect } from 'react'
import { useTranslations } from 'next-intl'
import { apiFetch } from '@/lib/api'
import { useAuthStore } from '@/store/auth'
import { SPEECH_PAUSE_OPTIONS, type SpeechPause } from '@/lib/conversation-vad'

export function ConversationSection({ title }: { title?: string } = {}) {
  const t = useTranslations('settings')
  const user = useAuthStore((s) => s.user)
  const sessionVersion = useAuthStore((s) => s.sessionVersion)
  const savingConv = useAuthStore((s) => s.conversationTimingSave !== null)
  const userId = user?.id
  const duration = user?.conversation_max_duration
  const inactivity = user?.conversation_inactivity_timeout
  const pause = user?.conversation_speech_pause

  const [convMaxDuration, setConvMaxDuration] = useState<900 | 1800>(1800)
  const [convInactivityTimeout, setConvInactivityTimeout] = useState<
    60 | 180 | 300
  >(180)
  const [convSpeechPause, setConvSpeechPause] = useState<SpeechPause>(0)
  const [convMessage, setConvMessage] = useState<{
    type: 'ok' | 'err'
    text: string
  } | null>(null)

  useEffect(() => {
    setConvMaxDuration((duration as 900 | 1800) || 1800)
    setConvInactivityTimeout((inactivity as 60 | 180 | 300) || 180)
    setConvSpeechPause((pause as SpeechPause) || 0)
  }, [sessionVersion, userId, duration, inactivity, pause])

  async function handleSaveConversation() {
    const state = useAuthStore.getState()
    if (
      !user ||
      !state.accessToken ||
      state.sessionVersion !== sessionVersion ||
      state.user?.id !== user.id ||
      state.conversationTimingSave !== null
    ) {
      return
    }

    const save = Symbol()
    useAuthStore.setState({ conversationTimingSave: save })
    setConvMessage(null)
    try {
      const res = await apiFetch('/api/auth/me', {
        method: 'PATCH',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          conversation_max_duration: convMaxDuration,
          conversation_inactivity_timeout: convInactivityTimeout,
          conversation_speech_pause: convSpeechPause,
        }),
      })
      if (!res.ok) throw new Error(t('saveFailed'))
      const updated = await res.json()
      const current = useAuthStore.getState()
      if (
        current.conversationTimingSave !== save ||
        current.user?.id !== user.id
      ) {
        return
      }
      if (updated.id !== user.id) throw new Error(t('saveFailed'))
      useAuthStore.setState({
        user: {
          ...current.user,
          conversation_max_duration: updated.conversation_max_duration,
          conversation_inactivity_timeout:
            updated.conversation_inactivity_timeout,
          conversation_speech_pause: updated.conversation_speech_pause,
        },
        preferenceRevisions: {
          ...current.preferenceRevisions,
          conversationTiming:
            current.preferenceRevisions.conversationTiming + 1,
        },
      })
      setConvMessage({ type: 'ok', text: t('conversationSaved') })
    } catch {
      if (useAuthStore.getState().conversationTimingSave === save) {
        setConvMessage({ type: 'err', text: t('saveFailed') })
      }
    } finally {
      if (useAuthStore.getState().conversationTimingSave === save) {
        useAuthStore.setState({ conversationTimingSave: null })
      }
    }
  }

  return (
    <div className="border-fl-border bg-fl-surface border p-6">
      <div className="border-fl-border mb-5 flex items-center gap-2 border-b pb-4">
        <span className="text-fl-label text-fl-muted-2">●</span>
        <span className="text-fl-label text-fl-muted-2 font-mono tracking-widest uppercase">
          {title ?? t('sectionConversation')}
        </span>
      </div>

      <div className="space-y-5">
        <div>
          <label className="text-fl-muted-2 mb-2 block font-mono text-xs tracking-widest uppercase">
            {t('conversationMaxDuration')}
          </label>
          <div className="flex gap-2">
            {([900, 1800] as const).map((val) => (
              <button
                key={val}
                type="button"
                disabled={savingConv}
                onClick={() => setConvMaxDuration(val)}
                className={`flex-1 border py-3 font-mono text-xs tracking-widest uppercase transition-colors disabled:opacity-40 ${
                  convMaxDuration === val
                    ? 'border-fl-accent bg-fl-accent text-fl-accent-fg'
                    : 'border-fl-border text-fl-muted-2 hover:border-fl-border-2 hover:text-fl-fg'
                }`}
              >
                {val === 900 ? t('min15') : t('min30')}
              </button>
            ))}
          </div>
        </div>

        <div>
          <label className="text-fl-muted-2 mb-2 block font-mono text-xs tracking-widest uppercase">
            {t('conversationInactivityTimeout')}
          </label>
          <div className="flex gap-2">
            {([60, 180, 300] as const).map((val) => (
              <button
                key={val}
                type="button"
                disabled={savingConv}
                onClick={() => setConvInactivityTimeout(val)}
                className={`flex-1 border py-3 font-mono text-xs tracking-widest uppercase transition-colors disabled:opacity-40 ${
                  convInactivityTimeout === val
                    ? 'border-fl-accent bg-fl-accent text-fl-accent-fg'
                    : 'border-fl-border text-fl-muted-2 hover:border-fl-border-2 hover:text-fl-fg'
                }`}
              >
                {val === 60 ? t('min1') : val === 180 ? t('min3') : t('min5')}
              </button>
            ))}
          </div>
        </div>

        <div>
          <label className="text-fl-muted-2 mb-2 block font-mono text-xs tracking-widest uppercase">
            {t('conversationSpeechPause')}
          </label>
          <div className="grid grid-cols-2 gap-2 sm:grid-cols-4">
            {SPEECH_PAUSE_OPTIONS.map((val) => (
              <button
                key={val}
                type="button"
                disabled={savingConv}
                onClick={() => setConvSpeechPause(val)}
                className={`border py-3 font-mono text-xs tracking-widest uppercase transition-colors disabled:opacity-40 ${
                  convSpeechPause === val
                    ? 'border-fl-accent bg-fl-accent text-fl-accent-fg'
                    : 'border-fl-border text-fl-muted-2 hover:border-fl-border-2 hover:text-fl-fg'
                }`}
              >
                {val === 0
                  ? t('speechPauseAuto')
                  : val === 1000
                    ? t('speechPauseSec1')
                    : val === 2000
                      ? t('speechPauseSec2')
                      : t('speechPauseSec3')}
              </button>
            ))}
          </div>
          <p className="text-fl-hint text-fl-muted-4 mt-2 font-mono">
            {t('conversationSpeechPauseHint')}
          </p>
        </div>

        {convMessage && (
          <div
            className={`border px-4 py-3 font-mono text-xs ${convMessage.type === 'ok' ? 'border-fl-border text-fl-muted-1' : 'border-fl-error/40 text-fl-error'}`}
          >
            {convMessage.type === 'ok' ? '✓ ' : '✕ '}
            {convMessage.text}
          </div>
        )}

        <button
          onClick={handleSaveConversation}
          disabled={savingConv}
          className="bg-fl-accent text-fl-accent-fg hover:bg-fl-accent/90 w-full py-3 font-mono text-sm font-bold tracking-widest uppercase transition-colors disabled:opacity-40"
        >
          {savingConv ? t('saving') : t('saveConversation')}
        </button>
      </div>
    </div>
  )
}
