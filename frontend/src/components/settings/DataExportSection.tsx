'use client'

import {
  useCallback,
  useEffect,
  useId,
  useLayoutEffect,
  useRef,
  useState,
} from 'react'
import { useTranslations } from 'next-intl'
import {
  Modal,
  ModalClose,
  ModalDescription,
  ModalTitle,
} from '@/components/ui/modal'
import {
  downloadArchive,
  requestDataExport,
  type ExportError,
} from '@/lib/data-export'
import { useAuthStore } from '@/store/auth'

type Status = 'closed' | 'ready' | 'preparing' | ExportError

export function DataExportSection({ embedded = false }: { embedded?: boolean }) {
  const t = useTranslations('settings.dataExport')
  const tCommon = useTranslations('common')
  const id = useId()
  const opener = useRef<HTMLButtonElement>(null)
  const password = useRef<HTMLInputElement>(null)
  const request = useRef<AbortController | null>(null)
  const [status, setStatus] = useState<Status>('closed')
  const [retryAfter, setRetryAfter] = useState(0)
  const preparing = status === 'preparing'
  const error = status !== 'closed' && status !== 'ready' && !preparing

  const close = useCallback(() => {
    request.current?.abort()
    request.current = null
    if (password.current) password.current.value = ''
    setStatus('closed')
  }, [])

  useLayoutEffect(() => {
    const unsubscribe = useAuthStore.subscribe((state, previous) => {
      if (
        state.sessionVersion !== previous.sessionVersion ||
        state.user?.id !== previous.user?.id
      ) {
        close()
        setRetryAfter(0)
      }
    })
    return () => {
      unsubscribe()
      request.current?.abort()
    }
  }, [close])

  useEffect(() => {
    if (!retryAfter) return
    const timer = setTimeout(() => setRetryAfter(0), retryAfter)
    return () => clearTimeout(timer)
  }, [retryAfter])

  async function submit(event: React.FormEvent) {
    event.preventDefault()
    if (request.current || retryAfter || !password.current) return
    const { user, sessionVersion } = useAuthStore.getState()
    if (!user) return
    const userId = user.id
    const value = password.current.value
    password.current.value = ''
    // HTML maxlength counts UTF-16 units, while the API counts Unicode characters.
    if (!value || Array.from(value).length > 25) {
      setStatus('invalidPassword')
      password.current.focus()
      return
    }

    const controller = new AbortController()
    request.current = controller
    const isCurrent = () => {
      const state = useAuthStore.getState()
      return (
        !controller.signal.aborted &&
        state.user?.id === userId &&
        state.sessionVersion === sessionVersion
      )
    }
    setStatus('preparing')
    try {
      const result = await requestDataExport(value, controller.signal)
      if (!isCurrent()) return
      if ('error' in result) {
        setStatus(result.error)
        setRetryAfter(result.retryAfter ?? 0)
        password.current?.focus()
        return
      }
      downloadArchive(result.blob, result.filename)
      setStatus('closed')
    } catch {
      if (isCurrent()) {
        setStatus('failed')
        password.current?.focus()
      }
    } finally {
      if (request.current === controller) request.current = null
    }
  }

  return (
    <section
      aria-label={t('title')}
      className={
        embedded
          ? 'space-y-3'
          : 'border-fl-border bg-fl-surface space-y-3 border p-6'
      }
    >
      <p className="text-fl-muted-1 text-sm leading-relaxed">
        {t('description')}
      </p>
      <p className="text-fl-fg text-sm font-medium">{t('warning')}</p>
      <button
        ref={opener}
        type="button"
        className="fl-btn-secondary w-full"
        aria-haspopup="dialog"
        onClick={() => setStatus(retryAfter ? 'rateLimited' : 'ready')}
      >
        {t('title')}
      </button>
      <Modal
        open={status !== 'closed'}
        onClose={close}
        size="form"
        initialFocus={password}
        finalFocus={opener}
      >
        <header className="border-fl-border flex shrink-0 items-center gap-2 border-b px-6 py-4">
          <ModalTitle className="text-fl-fg flex-1 text-base font-semibold">
            {t('title')}
          </ModalTitle>
          <ModalClose className="fl-btn-icon" aria-label={tCommon('close')}>
            ✕
          </ModalClose>
        </header>
        <form className="flex min-h-0 flex-col" onSubmit={submit}>
          <div className="fl-modal-body space-y-4 p-6">
            <ModalDescription className="text-fl-muted-1 text-sm leading-relaxed">
              {t('warning')}
            </ModalDescription>
            <div className="flex flex-col gap-1">
              <label htmlFor={id} className="text-fl-fg text-sm font-medium">
                {t('password')}
              </label>
              <input
                ref={password}
                id={id}
                type="password"
                autoComplete="current-password"
                required
                readOnly={preparing}
                aria-invalid={status === 'invalidPassword'}
                aria-describedby={error ? `${id}-error` : undefined}
                className="border-fl-border bg-fl-bg text-fl-fg focus-visible:outline-fl-accent min-h-11 min-w-0 border px-3 py-2 focus-visible:outline-2 focus-visible:outline-offset-2"
              />
            </div>
            <span className="sr-only" role="status">
              {preparing && t('preparing')}
            </span>
            {error && (
              <p
                id={`${id}-error`}
                role="alert"
                className="text-fl-error-fg text-sm"
              >
                {t(status)}
              </p>
            )}
          </div>
          <footer className="flex shrink-0 gap-2 px-6 pb-6">
            <ModalClose className="fl-btn-secondary flex-1">
              {tCommon('cancel')}
            </ModalClose>
            <button
              type="submit"
              className="fl-btn-primary flex-1"
              disabled={preparing || retryAfter > 0}
              aria-busy={preparing}
            >
              {preparing ? t('preparing') : t('download')}
            </button>
          </footer>
        </form>
      </Modal>
    </section>
  )
}
