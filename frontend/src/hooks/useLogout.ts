'use client'

import { useEffect, useRef, useState } from 'react'
import { useRouter } from 'next/navigation'
import { useAuthStore } from '@/store/auth'
import { apiFetch } from '@/lib/api'

export function useLogout() {
  const router = useRouter()
  const [status, setStatus] = useState<
    'closed' | 'ready' | 'pending' | 'error'
  >('closed')
  const pending = useRef(false)

  useEffect(() => {
    return useAuthStore.subscribe((state, previous) => {
      if (
        state.sessionVersion !== previous.sessionVersion ||
        state.user?.id !== previous.user?.id
      ) {
        pending.current = false
        setStatus('closed')
      }
    })
  }, [])

  async function handleLogout() {
    if (pending.current || (status !== 'ready' && status !== 'error')) return
    const { sessionVersion, user } = useAuthStore.getState()
    const isCurrent = () => {
      const state = useAuthStore.getState()
      return (
        state.sessionVersion === sessionVersion && state.user?.id === user?.id
      )
    }
    pending.current = true
    setStatus('pending')
    try {
      await apiFetch('/api/auth/logout', {
        method: 'POST',
        signal: AbortSignal.timeout(20_000),
      })
    } catch {
      if (isCurrent()) {
        pending.current = false
        setStatus('error')
      }
      return
    }
    if (!isCurrent()) return
    useAuthStore.getState().logout()
    router.push('/login')
  }

  return {
    open: status !== 'closed',
    confirming: status === 'pending',
    failed: status === 'error',
    show: () => {
      if (!pending.current) setStatus('ready')
    },
    cancel: () => {
      if (!pending.current) setStatus('closed')
    },
    confirm: handleLogout,
  }
}
