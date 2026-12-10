'use client'

import { useEffect, useId, useState, useRef, useMemo } from 'react'
import Image from 'next/image'
import Link from 'next/link'
import { useRouter } from 'next/navigation'
import { useTranslations } from 'next-intl'
import { getAddableLanguageCodes, useLanguageStore } from '@/store/language'
import { useAuthStore } from '@/store/auth'
import { getLanguageByCode } from '@/lib/target-languages'
import { trackBrowserEvent } from '@/lib/analytics'

export default function LanguageSwitcher({
  onNavigate,
}: {
  onNavigate?: () => void
}) {
  const tLang = useTranslations('languages')
  const tTarget = useTranslations('targetLanguages')
  const tCommon = useTranslations('common')
  const router = useRouter()
  const activeLanguage = useLanguageStore((s) => s.activeLanguage)
  const userLanguages = useLanguageStore((s) => s.userLanguages)
  const availableCodes = useLanguageStore((s) => s.availableLanguageCodes)
  const isSwitching = useLanguageStore((s) => s.isSwitching)
  const needsRefresh = useLanguageStore((s) => s.needsRefresh)
  const fetchLanguages = useLanguageStore((s) => s.fetchLanguages)
  const switchLanguage = useLanguageStore((s) => s.switchLanguage)
  const sessionVersion = useAuthStore((s) => s.sessionVersion)

  const [open, setOpen] = useState(false)
  const [toast, setToast] = useState(false)
  const [toastMsg, setToastMsg] = useState('')
  const [loadState, setLoadState] = useState<'loading' | 'ready' | 'error'>(
    'loading'
  )
  const [attempt, setAttempt] = useState(0)
  const ref = useRef<HTMLDivElement>(null)
  const trigger = useRef<HTMLButtonElement>(null)
  const optionsId = useId()

  useEffect(() => {
    const controller = new AbortController()
    setLoadState('loading')
    void fetchLanguages(controller.signal).then((ok) => {
      if (!controller.signal.aborted) setLoadState(ok ? 'ready' : 'error')
    })
    return () => controller.abort()
  }, [fetchLanguages, attempt, sessionVersion])

  useEffect(() => {
    if (!needsRefresh || isSwitching) return
    const controller = new AbortController()
    setLoadState('loading')
    void fetchLanguages(controller.signal).then((ok) => {
      if (!controller.signal.aborted) setLoadState(ok ? 'ready' : 'error')
    })
    return () => controller.abort()
  }, [needsRefresh, isSwitching, fetchLanguages])

  useEffect(() => {
    function handleClick(e: MouseEvent) {
      if (ref.current && !ref.current.contains(e.target as Node)) {
        setOpen(false)
      }
    }
    if (open) {
      document.addEventListener('mousedown', handleClick)
      return () => document.removeEventListener('mousedown', handleClick)
    }
  }, [open])

  async function handleSwitch(code: string) {
    setOpen(false)
    const snapshot = useLanguageStore.getState()
    if (
      snapshot.isSwitching ||
      snapshot.needsRefresh ||
      code === activeLanguage?.code
    )
      return
    setToast(false)
    // Capture target language info before switching (store will update after)
    const targetInfo = userLanguages.find((l) => l.target_language === code)
    const ok = await switchLanguage(code)
    if (ok) {
      const langName = tTarget(code)
      const level = targetInfo?.plan?.cefr_level
      setToastMsg(
        level ? tLang('switched', { language: langName, level }) : langName
      )
      setToast(true)
      setTimeout(() => setToast(false), 2500)
      router.refresh()
    }
  }

  const skeleton = useMemo(
    () => (
      <div
        role="status"
        aria-label={tCommon('loading')}
        className="flex animate-pulse items-center gap-2 px-5 py-2.5 motion-reduce:animate-none"
      >
        <div className="bg-fl-border h-3.5 w-5 rounded-sm" />
        <div className="bg-fl-border h-3 w-20 rounded" />
      </div>
    ),
    [tCommon]
  )

  if (loadState === 'error' && (!activeLanguage || needsRefresh)) {
    return (
      <div className="space-y-2 px-5 py-2.5">
        <p role="alert" className="text-fl-error-fg text-xs">
          {tCommon('errorMessage')}
        </p>
        <button
          disabled={isSwitching}
          onClick={() => setAttempt((value) => value + 1)}
          className="fl-btn-text fl-btn-compact"
        >
          {tCommon('retry')}
        </button>
      </div>
    )
  }

  if (!activeLanguage) {
    if (loadState === 'loading') return skeleton
    return (
      <Link
        href="/settings/studies#languages"
        onNavigate={onNavigate}
        className="text-fl-muted-2 hover:text-fl-fg block px-5 py-2.5 text-xs"
      >
        {tLang(userLanguages.length === 0 ? 'noLanguages' : 'selectLanguage')}
      </Link>
    )
  }

  const canAdd =
    !isSwitching &&
    !needsRefresh &&
    getAddableLanguageCodes(availableCodes, userLanguages).length > 0
  const hasChoices = userLanguages.length > 1 || canAdd

  return (
    <div
      ref={ref}
      className="relative w-full"
      onKeyDown={(event) => {
        if (open && event.key === 'Escape') {
          event.stopPropagation()
          setOpen(false)
          trigger.current?.focus()
        }
      }}
    >
      {toast && (
        <div className="pointer-events-none fixed inset-x-0 top-16 z-50 flex justify-center">
          <div className="animate-in fade-in slide-in-from-top-2 border-fl-border bg-fl-surface text-fl-muted-1 pointer-events-auto border px-4 py-2 font-mono text-xs tracking-widest uppercase shadow-lg motion-reduce:animate-none">
            {toastMsg}
          </div>
        </div>
      )}

      <button
        ref={trigger}
        aria-expanded={hasChoices ? open : undefined}
        aria-controls={open && hasChoices ? optionsId : undefined}
        aria-busy={isSwitching}
        onClick={() => {
          if (!hasChoices) return
          if (!open) trackBrowserEvent('language_selector_opened')
          setOpen(!open)
        }}
        disabled={!hasChoices || isSwitching || needsRefresh}
        className="fl-btn-text hover:bg-fl-surface w-full justify-start px-5 hover:no-underline"
      >
        <Image
          src={activeLanguage.flagPath}
          alt=""
          width={20}
          height={14}
          className="shrink-0 object-cover"
        />
        <span className="truncate">
          {isSwitching ? tCommon('loading') : tTarget(activeLanguage.code)}
        </span>
        {hasChoices && (
          <span
            aria-hidden="true"
            className="text-fl-label text-fl-muted-4 ml-auto"
          >
            {open ? '▴' : '▾'}
          </span>
        )}
      </button>

      {open && hasChoices && (
        <div
          id={optionsId}
          className="border-fl-border bg-fl-bg absolute top-full right-0 left-0 z-50 max-h-[50dvh] overflow-y-auto overscroll-contain border py-1 shadow-lg"
        >
          {[...userLanguages]
            .sort((a, b) =>
              tTarget(a.target_language).localeCompare(
                tTarget(b.target_language)
              )
            )
            .map((ulang) => {
              const lang = getLanguageByCode(ulang.target_language)
              if (!lang) return null
              return (
                <button
                  key={ulang.target_language}
                  onClick={() => handleSwitch(ulang.target_language)}
                  disabled={isSwitching || needsRefresh}
                  aria-pressed={ulang.is_active}
                  className={`focus-visible:outline-fl-accent flex min-h-11 w-full items-center gap-2 px-5 py-2.5 text-left text-sm transition-colors focus-visible:outline-2 ${
                    ulang.is_active
                      ? 'text-fl-fg bg-fl-surface'
                      : 'text-fl-muted-2 hover:text-fl-fg hover:bg-fl-surface'
                  }`}
                >
                  <Image
                    src={lang.flagPath}
                    alt=""
                    width={20}
                    height={14}
                    className="shrink-0 object-cover"
                  />
                  <span className="truncate">{tTarget(lang.code)}</span>
                  {ulang.plan?.cefr_level && (
                    <span className="text-fl-label text-fl-accent ml-1 font-mono">
                      {ulang.plan.cefr_level}
                    </span>
                  )}
                  {ulang.is_active && (
                    <span
                      aria-hidden="true"
                      className="text-fl-label text-fl-accent ml-auto"
                    >
                      ✓
                    </span>
                  )}
                </button>
              )
            })}
          {canAdd && (
            <Link
              href="/settings/studies?addLanguage=1#languages"
              onNavigate={() => {
                setOpen(false)
                onNavigate?.()
              }}
              className="fl-btn-text hover:bg-fl-surface w-full justify-start px-5 hover:no-underline"
            >
              <span aria-hidden="true">+</span>
              {tLang('addLanguage')}
            </Link>
          )}
        </div>
      )}
    </div>
  )
}
