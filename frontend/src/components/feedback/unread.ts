'use client'

import { createContext, useEffect, useState } from 'react'
import { apiFetch } from '@/lib/api'

interface FeedbackSummary {
  unread_count: number
  unread_features: number
  unread_bugs: number
}

interface UnreadState {
  sessionVersion: number
  summary?: FeedbackSummary
  status: 'loading' | 'ready' | 'error'
}

export const FeedbackUnreadContext = createContext<UnreadState | null>(null)

export const feedbackReadEvent = 'freelingo:feedback-read'

export function refreshFeedbackUnread() {
  window.dispatchEvent(new Event(feedbackReadEvent))
}

export function useFeedbackUnread(ready: boolean, sessionVersion: number) {
  const [state, setState] = useState<UnreadState | null>(null)

  useEffect(() => {
    if (!ready) return
    let active: AbortController | undefined

    async function refresh() {
      active?.abort()
      const request = new AbortController()
      active = request
      const signal = AbortSignal.any([
        request.signal,
        AbortSignal.timeout(20_000),
      ])
      setState((prev) => ({
        sessionVersion,
        summary:
          prev?.sessionVersion === sessionVersion ? prev.summary : undefined,
        status: 'loading',
      }))
      try {
        const res = await apiFetch('/api/feedback/unread-summary', { signal })
        if (!res.ok) throw new Error()
        const summary: FeedbackSummary = await res.json()
        signal.throwIfAborted()
        setState({ sessionVersion, summary, status: 'ready' })
      } catch {
        if (!request.signal.aborted)
          setState({ sessionVersion, status: 'error' })
      }
    }

    refresh()
    window.addEventListener(feedbackReadEvent, refresh)
    return () => {
      active?.abort()
      window.removeEventListener(feedbackReadEvent, refresh)
    }
  }, [ready, sessionVersion])

  return state?.sessionVersion === sessionVersion ? state : null
}
