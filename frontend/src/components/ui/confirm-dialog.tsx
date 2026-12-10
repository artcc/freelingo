'use client'

import { useRef, type ReactNode } from 'react'
import { useTranslations } from 'next-intl'
import { Modal, ModalClose, ModalDescription, ModalTitle } from './modal'

interface ConfirmDialogProps {
  open: boolean
  title: ReactNode
  message: string
  confirmLabel?: string
  cancelLabel?: string
  danger?: boolean
  confirming?: boolean
  error?: ReactNode
  onConfirm: () => void
  onCancel: () => void
}

export function ConfirmDialog({
  open,
  title,
  message,
  confirmLabel = 'Confirm',
  cancelLabel,
  danger = false,
  confirming = false,
  error,
  onConfirm,
  onCancel,
}: ConfirmDialogProps) {
  const tCommon = useTranslations('common')
  const cancelRef = useRef<HTMLButtonElement>(null)

  return (
    <Modal
      open={open}
      onClose={onCancel}
      size="confirm"
      busy={confirming}
      initialFocus={cancelRef}
    >
      <header className="border-fl-border flex shrink-0 items-center gap-2 border-b px-6 py-4">
        <span
          aria-hidden="true"
          className={`text-fl-label ${danger ? 'text-fl-error-fg' : 'text-fl-muted-2'}`}
        >
          ●
        </span>
        <ModalTitle className="text-fl-label text-fl-muted-2 font-mono tracking-widest uppercase">
          {title}
        </ModalTitle>
      </header>
      <div className="fl-modal-body px-6 py-6">
        <ModalDescription className="text-fl-muted-0 font-mono text-sm leading-relaxed">
          {message}
        </ModalDescription>
        {error && (
          <p role="alert" className="text-fl-error-fg mt-3 font-mono text-xs">
            {error}
          </p>
        )}
      </div>
      <footer className="flex shrink-0 gap-2 px-6 pb-6">
        <ModalClose
          ref={cancelRef}
          disabled={confirming}
          className="fl-btn-secondary flex-1"
        >
          {cancelLabel ?? tCommon('cancel')}
        </ModalClose>
        <button
          type="button"
          onClick={onConfirm}
          disabled={confirming}
          aria-busy={confirming}
          className={`flex-1 ${danger ? 'fl-btn-danger' : 'fl-btn-primary'}`}
        >
          {confirmLabel}
        </button>
      </footer>
    </Modal>
  )
}
