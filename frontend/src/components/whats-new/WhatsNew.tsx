'use client'

import { useState, useEffect, useCallback, useMemo } from 'react'
import Image from 'next/image'
import { useTranslations, useMessages } from 'next-intl'
import { CircleDot } from 'lucide-react'
import {
  Modal,
  ModalClose,
  ModalDescription,
  ModalTitle,
} from '@/components/ui/modal'
import { TOUR_STORAGE_KEY } from '@/lib/onboarding-tour'

export const WHATS_NEW_VERSION = 'v1.14.45'
const STORAGE_KEY = `fl_whats_new_seen_${WHATS_NEW_VERSION}`

export default function WhatsNew() {
  const t = useTranslations('whatsNew')
  const messages = useMessages()
  const [visible, setVisible] = useState(false)

  // Derive entries from raw messages — avoids relying on next-intl throwing on
  // missing keys (it doesn't: it returns the key path as a string instead).
  const entries = useMemo(() => {
    const ns = ((messages as Record<string, unknown>)['whatsNew'] ??
      {}) as Record<string, unknown>
    return Object.keys(ns)
      .filter((k) => /^entry\d+$/.test(k))
      .sort((a, b) => parseInt(a.slice(5)) - parseInt(b.slice(5)))
      .map((k) => {
        const entry = ns[k] as { label: string; desc: string }
        return { key: k, label: entry.label, desc: entry.desc }
      })
  }, [messages])

  useEffect(() => {
    try {
      const tourDone = localStorage.getItem(TOUR_STORAGE_KEY)
      const seen = localStorage.getItem(STORAGE_KEY)
      if (tourDone && !seen) setVisible(true)
    } catch {
      // Without a readable tour flag we cannot establish announcement eligibility.
    }
  }, [])

  const dismiss = useCallback(() => {
    try {
      localStorage.setItem(STORAGE_KEY, '1')
    } catch {
      // Dismiss this visit even if the browser cannot remember it.
    }
    setVisible(false)
  }, [])

  return (
    <Modal open={visible} onClose={dismiss} size="form" dismissOnBackdrop>
      <div className="border-fl-border flex shrink-0 items-center gap-3 border-b px-5 pt-5 pb-4">
        <Image
          src="/logo_update.png"
          alt=""
          width={85}
          height={85}
          className="h-[85px] w-[85px] shrink-0 object-contain"
        />
        <div>
          <ModalTitle className="text-fl-label text-fl-muted-2 font-sans tracking-widest uppercase">
            {t('title')}
          </ModalTitle>
          <ModalDescription className="text-fl-hint text-fl-muted-4 font-code tracking-widest">
            {t('version')}
          </ModalDescription>
        </div>
      </div>

      <div className="fl-modal-body space-y-5 px-5 py-5">
        {entries.map((entry) => (
          <div key={entry.key} className="flex gap-3">
            <CircleDot
              className="text-fl-accent mt-0.5 h-3.5 w-3.5 shrink-0"
              aria-hidden="true"
            />
            <div>
              <p className="text-fl-fg mb-1 font-sans text-sm font-semibold">
                {entry.label}
              </p>
              <p className="text-fl-muted-1 font-sans text-sm leading-relaxed">
                {t.rich(`${entry.key}.desc`, {
                  bold: (chunks) => (
                    <strong className="text-fl-fg font-semibold">
                      {chunks}
                    </strong>
                  ),
                })}
              </p>
            </div>
          </div>
        ))}
      </div>

      <div className="border-fl-border flex shrink-0 justify-end border-t px-5 pt-3 pb-5">
        <ModalClose className="fl-btn-primary">{t('cta')} →</ModalClose>
      </div>
    </Modal>
  )
}
