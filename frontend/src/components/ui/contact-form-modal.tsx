'use client'

import { useEffect, useEffectEvent, useId, useRef, useState } from 'react'
import { useTranslations } from 'next-intl'
import { Loader2 } from 'lucide-react'
import { Modal, ModalClose, ModalTitle } from '@/components/ui/modal'

interface ContactFormModalProps {
  open: boolean
  onClose: () => void
}

type Status = 'idle' | 'loading' | 'success' | 'error' | 'unknown'

export function ContactFormModal({ open, onClose }: ContactFormModalProps) {
  return open ? <ContactForm onClose={onClose} /> : null
}

function ContactForm({ onClose }: Pick<ContactFormModalProps, 'onClose'>) {
  const t = useTranslations('contact')
  const tCommon = useTranslations('common')
  const formId = useId()
  const emailInput = useRef<HTMLInputElement>(null)
  const request = useRef<AbortController | null>(null)
  const [email, setEmail] = useState('')
  const [subject, setSubject] = useState('')
  const [description, setDescription] = useState('')
  const [status, setStatus] = useState<Status>('idle')
  const isLoading = status === 'loading'
  const closeAfterSuccess = useEffectEvent(onClose)

  useEffect(() => () => request.current?.abort(), [])

  useEffect(() => {
    if (status !== 'success') return
    const timer = setTimeout(() => closeAfterSuccess(), 2000)
    return () => clearTimeout(timer)
  }, [status])

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault()
    if (request.current || status === 'unknown') return
    const controller = new AbortController()
    request.current = controller
    setStatus('loading')
    try {
      const signal = AbortSignal.any([
        controller.signal,
        AbortSignal.timeout(20_000),
      ])
      const res = await fetch('/api/contact', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ email, subject, description }),
        signal,
      })
      signal.throwIfAborted()
      if (res.status === 204) setStatus('success')
      else if (res.ok || res.status === 408 || res.status >= 500)
        setStatus('unknown')
      else setStatus('error')
    } catch {
      if (!controller.signal.aborted) setStatus('unknown')
    } finally {
      request.current = null
    }
  }

  return (
    <Modal
      open
      onClose={onClose}
      busy={isLoading}
      size="form"
      initialFocus={emailInput}
    >
      <div className="border-fl-border flex shrink-0 items-center gap-2 border-b px-6 py-4">
        <span aria-hidden="true" className="text-fl-label text-fl-muted-2">
          ●
        </span>
        <ModalTitle className="text-fl-label text-fl-muted-2 flex-1 font-mono tracking-widest uppercase">
          {t('title')}
        </ModalTitle>
        <ModalClose
          disabled={isLoading}
          className="fl-btn-icon"
          aria-label={tCommon('close')}
        >
          ✕
        </ModalClose>
      </div>

      {status === 'success' ? (
        <div
          role="status"
          className="fl-modal-body flex flex-col items-center gap-3 px-6 py-10"
        >
          <span className="text-fl-success font-mono text-sm tracking-widest uppercase">
            ✓ {t('sent')}
          </span>
        </div>
      ) : (
        <form onSubmit={handleSubmit} className="flex min-h-0 flex-col">
          <div className="fl-modal-body flex flex-col gap-4 px-6 py-6">
            <div className="flex flex-col gap-1">
              <label
                htmlFor={`${formId}-email`}
                className="text-fl-muted-3 font-mono text-xs tracking-widest uppercase"
              >
                {t('labelEmail')}
              </label>
              <input
                ref={emailInput}
                id={`${formId}-email`}
                type="email"
                required
                value={email}
                readOnly={status === 'unknown'}
                onChange={(e) => setEmail(e.target.value)}
                disabled={isLoading}
                className="border-fl-border bg-fl-bg text-fl-fg placeholder:text-fl-muted-3 focus:border-fl-border-2 border px-3 py-2 font-mono text-xs transition-colors focus:outline-none disabled:opacity-50"
                placeholder={t('placeholderEmail')}
              />
            </div>
            <div className="flex flex-col gap-1">
              <label
                htmlFor={`${formId}-subject`}
                className="text-fl-muted-3 font-mono text-xs tracking-widest uppercase"
              >
                {t('labelSubject')}
              </label>
              <input
                id={`${formId}-subject`}
                type="text"
                required
                maxLength={200}
                value={subject}
                readOnly={status === 'unknown'}
                onChange={(e) => setSubject(e.target.value)}
                disabled={isLoading}
                className="border-fl-border bg-fl-bg text-fl-fg placeholder:text-fl-muted-3 focus:border-fl-border-2 border px-3 py-2 font-mono text-xs transition-colors focus:outline-none disabled:opacity-50"
                placeholder={t('placeholderSubject')}
              />
            </div>
            <div className="flex flex-col gap-1">
              <label
                htmlFor={`${formId}-description`}
                className="text-fl-muted-3 font-mono text-xs tracking-widest uppercase"
              >
                {t('labelDescription')}
              </label>
              <textarea
                id={`${formId}-description`}
                required
                maxLength={5000}
                rows={5}
                value={description}
                readOnly={status === 'unknown'}
                onChange={(e) => setDescription(e.target.value)}
                disabled={isLoading}
                className="border-fl-border bg-fl-bg text-fl-fg placeholder:text-fl-muted-3 focus:border-fl-border-2 min-h-[98px] resize-y border px-3 py-2 font-mono text-xs transition-colors focus:outline-none disabled:opacity-50"
                placeholder={t('placeholderDescription')}
              />
            </div>
            {(status === 'error' || status === 'unknown') && (
              <p
                role="alert"
                className="text-fl-error-fg font-mono text-xs leading-relaxed"
              >
                {status === 'unknown'
                  ? tCommon('submissionUnknown')
                  : t('errorGeneric')}
              </p>
            )}
          </div>

          <div className="flex shrink-0 gap-2 px-6 pb-6">
            <ModalClose
              disabled={isLoading}
              className="fl-btn-secondary flex-1"
            >
              {status === 'unknown' ? tCommon('close') : tCommon('cancel')}
            </ModalClose>
            {status !== 'unknown' && (
              <button
                type="submit"
                disabled={isLoading}
                aria-busy={isLoading}
                className="fl-btn-primary flex-1"
              >
                {isLoading ? (
                  <>
                    <Loader2 className="mr-2 inline h-4 w-4 animate-spin" />
                    {t('sending')}
                  </>
                ) : (
                  t('send')
                )}
              </button>
            )}
          </div>
        </form>
      )}
    </Modal>
  )
}
