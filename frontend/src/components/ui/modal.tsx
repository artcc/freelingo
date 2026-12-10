'use client'

import type { ReactNode } from 'react'
import { Dialog } from '@base-ui/react/dialog'
import { cn } from '@/lib/utils'

const widths = {
  confirm: 'max-w-sm',
  form: 'max-w-md',
  list: 'max-w-2xl',
  tour: 'max-w-3xl',
}

interface ModalProps {
  open: boolean
  onClose: () => void
  size: keyof typeof widths
  children: ReactNode
  busy?: boolean
  dismissOnBackdrop?: boolean
  bottomSheetOnMobile?: boolean
  initialFocus?: Dialog.Popup.Props['initialFocus']
  finalFocus?: Dialog.Popup.Props['finalFocus']
}

export function Modal({
  open,
  onClose,
  size,
  children,
  busy = false,
  dismissOnBackdrop = true,
  bottomSheetOnMobile = false,
  initialFocus,
  finalFocus,
}: ModalProps) {
  return (
    <Dialog.Root
      open={open}
      disablePointerDismissal={busy || !dismissOnBackdrop}
      onOpenChange={(nextOpen, details) => {
        if (nextOpen) return
        if (busy) details.cancel()
        else onClose()
      }}
    >
      <Dialog.Portal>
        <Dialog.Backdrop
          data-slot="modal-backdrop"
          className="fixed inset-0 z-[200] bg-black/70 backdrop-blur-sm"
        />
        <Dialog.Popup
          role={size === 'confirm' ? 'alertdialog' : 'dialog'}
          aria-modal="true"
          initialFocus={initialFocus}
          finalFocus={finalFocus}
          className={cn(
            'border-fl-border bg-fl-surface text-fl-fg fixed left-1/2 z-[200] flex max-h-[calc(100dvh-2rem)] -translate-x-1/2 flex-col overflow-y-auto overscroll-contain border shadow-2xl outline-none',
            widths[size],
            bottomSheetOnMobile
              ? 'bottom-0 w-full sm:top-1/2 sm:bottom-auto sm:w-[calc(100%-2rem)] sm:-translate-y-1/2'
              : 'top-1/2 w-[calc(100%-2rem)] -translate-y-1/2'
          )}
        >
          {children}
        </Dialog.Popup>
      </Dialog.Portal>
    </Dialog.Root>
  )
}

export const ModalTitle = Dialog.Title
export const ModalDescription = Dialog.Description
export const ModalClose = Dialog.Close
