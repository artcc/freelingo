'use client'

import { useEffect, useRef, useState, useCallback } from 'react'
import Image from 'next/image'
import Link from 'next/link'
import { useRouter, useSearchParams } from 'next/navigation'
import { useLocale, useTranslations } from 'next-intl'
import { getAddableLanguageCodes, useLanguageStore } from '@/store/language'
import { useAuthStore } from '@/store/auth'
import { getLanguageByCode } from '@/lib/target-languages'
import TargetLanguageSelector from '@/components/TargetLanguageSelector'
import { ConfirmDialog } from '@/components/ui/confirm-dialog'
import { Modal, ModalClose, ModalTitle } from '@/components/ui/modal'
import { PageLoading } from '@/components/ui/page-loading'
import type { UserLanguageInfo } from '@/store/language'

export function StudyLanguagesSection() {
  const sessionVersion = useAuthStore((s) => s.sessionVersion)
  return <StudyLanguages key={sessionVersion} sessionVersion={sessionVersion} />
}

function StudyLanguages({ sessionVersion }: { sessionVersion: number }) {
  const locale = useLocale()
  const t = useTranslations('languages')
  const tTarget = useTranslations('targetLanguages')
  const tCommon = useTranslations('common')
  const router = useRouter()
  const addRequested = useSearchParams().get('addLanguage') === '1'
  const userLanguages = useLanguageStore((s) => s.userLanguages)
  const needsRefresh = useLanguageStore((s) => s.needsRefresh)
  const isSwitching = useLanguageStore((s) => s.isSwitching)
  const fetchLanguages = useLanguageStore((s) => s.fetchLanguages)
  const switchLanguage = useLanguageStore((s) => s.switchLanguage)
  const addLanguage = useLanguageStore((s) => s.addLanguage)
  const removeLanguage = useLanguageStore((s) => s.removeLanguage)
  const mounted = useRef(false)
  const mutating = useRef(false)
  const addTitleRef = useRef<HTMLHeadingElement>(null)
  const addTriggerRef = useRef<HTMLButtonElement>(null)

  const [addModalOpen, setAddModalOpen] = useState(false)
  const [addError, setAddError] = useState<'rejected' | 'unconfirmed' | null>(
    null
  )
  const [deleteTarget, setDeleteTarget] = useState<UserLanguageInfo | null>(
    null
  )
  const [addingCode, setAddingCode] = useState('')
  const [adding, setAdding] = useState(false)
  const [deleting, setDeleting] = useState(false)
  const [switchingCode, setSwitchingCode] = useState<string | null>(null)
  const [toast, setToast] = useState('')
  const [loading, setLoading] = useState(true)
  const [failed, setFailed] = useState(false)
  const [attempt, setAttempt] = useState(0)
  const busy = adding || deleting || switchingCode !== null
  const unavailable = busy || isSwitching || loading || failed
  const blocked = unavailable || needsRefresh

  const load = useCallback(() => setAttempt((value) => value + 1), [])

  useEffect(() => {
    mounted.current = true
    return () => {
      mounted.current = false
    }
  }, [])

  function isCurrent() {
    return (
      mounted.current &&
      useAuthStore.getState().sessionVersion === sessionVersion
    )
  }

  useEffect(() => {
    const controller = new AbortController()
    setLoading(true)
    setFailed(false)
    void fetchLanguages(controller.signal).then((ok) => {
      if (controller.signal.aborted) return
      setFailed(!ok)
      setLoading(false)
    })
    return () => controller.abort()
  }, [fetchLanguages, attempt, sessionVersion])

  function beginMutation(allowStaleSummary = false) {
    const snapshot = useLanguageStore.getState()
    if (
      !isCurrent() ||
      unavailable ||
      mutating.current ||
      (!allowStaleSummary && snapshot.needsRefresh) ||
      snapshot.isSwitching
    )
      return false
    mutating.current = true
    return true
  }

  async function handleSwitch(info: UserLanguageInfo) {
    if (info.is_active || !beginMutation()) return
    setSwitchingCode(info.target_language)
    setToast('')
    const ok = await switchLanguage(info.target_language)
    mutating.current = false
    if (!isCurrent()) return
    setSwitchingCode(null)
    if (ok) {
      const level = info.plan?.cefr_level ?? ''
      setToast(
        t('switched', { language: tTarget(info.target_language), level })
      )
      setTimeout(() => setToast(''), 2500)
      router.refresh()
    } else {
      setToast(tCommon('errorMessage'))
    }
  }

  async function handleDelete() {
    if (!deleteTarget || !canRemove || !beginMutation()) return
    setDeleting(true)
    const ok = await removeLanguage(deleteTarget.target_language)
    mutating.current = false
    if (!isCurrent()) return
    setDeleting(false)
    if (!ok) {
      setToast(
        t('deleteError', {
          language: tTarget(deleteTarget.target_language),
        })
      )
      setDeleteTarget(null)
      return
    }
    setDeleteTarget(null)
  }

  async function handleAdd() {
    const reconcile = addError === 'unconfirmed'
    if (
      (!reconcile && !unusedCodes.includes(addingCode)) ||
      !beginMutation(reconcile)
    )
      return
    setAdding(true)
    setToast('')
    // A lost response can follow a committed addition. Retry the summary only.
    const ok = reconcile
      ? await fetchLanguages()
      : await addLanguage(addingCode)
    mutating.current = false
    if (!isCurrent()) return
    setAdding(false)
    const snapshot = useLanguageStore.getState()
    if (
      !ok ||
      (reconcile &&
        (snapshot.needsRefresh ||
          snapshot.isSwitching ||
          snapshot.activeLanguage?.code !== addingCode))
    ) {
      const needsSummary = snapshot.needsRefresh || (reconcile && !ok)
      setAddError(needsSummary ? 'unconfirmed' : 'rejected')
      return
    }
    setAddModalOpen(false)
    setAddingCode('')
    setAddError(null)
    router.push('/assessment')
  }

  const availableLanguageCodes = useLanguageStore(
    (s) => s.availableLanguageCodes
  )
  const unusedCodes = getAddableLanguageCodes(
    availableLanguageCodes,
    userLanguages
  )
  const hasAddableLanguages = unusedCodes.length > 0
  useEffect(() => {
    if (!addRequested || blocked) return
    // Consume this navigation once so closing or refreshing does not reopen the form.
    const url = new URL(window.location.href)
    url.searchParams.delete('addLanguage')
    window.history.replaceState(null, '', url.pathname + url.search + url.hash)
    if (hasAddableLanguages) {
      setAddError(null)
      setAddingCode('')
      setAddModalOpen(true)
    }
  }, [addRequested, blocked, hasAddableLanguages])
  const hasMultiple = userLanguages.length > 1
  const canRemove =
    hasMultiple &&
    userLanguages.some(
      (language) =>
        language.target_language === deleteTarget?.target_language &&
        !language.is_active
    )

  useEffect(() => {
    if (busy) return
    if (!canRemove || needsRefresh || isSwitching || failed) {
      setDeleteTarget(null)
    }
    if (isSwitching || failed || (needsRefresh && addError !== 'unconfirmed')) {
      setAddModalOpen(false)
      setAddingCode('')
      setAddError(null)
    }
  }, [busy, needsRefresh, isSwitching, failed, canRemove, addError])

  return (
    <>
      {needsRefresh && !failed && (
        <button onClick={load} disabled={loading} className="fl-btn-text mb-4">
          {tCommon('retry')}
        </button>
      )}
      {/* Toast */}
      {toast && (
        <div className="pointer-events-none fixed inset-x-0 top-16 z-50 flex justify-center">
          <div
            role="status"
            className="animate-in fade-in slide-in-from-top-2 border-fl-border bg-fl-surface text-fl-muted-1 pointer-events-auto border px-4 py-2 font-mono text-xs tracking-widest uppercase shadow-lg motion-reduce:animate-none"
          >
            {toast}
          </div>
        </div>
      )}

      {!loading && !failed && unusedCodes.length > 0 && (
        <div className="flex justify-end">
          <button
            ref={addTriggerRef}
            onClick={() => {
              setAddError(null)
              setAddModalOpen(true)
            }}
            disabled={blocked}
            className="fl-btn-primary"
          >
            + {t('addLanguage')}
          </button>
        </div>
      )}

      {/* Language cards */}
      {loading ? (
        <PageLoading fullScreen={false} />
      ) : failed ? (
        <div className="border-fl-border bg-fl-surface space-y-3 border p-6">
          <p role="alert" className="text-fl-error-fg text-sm">
            {tCommon('errorMessage')}
          </p>
          <button type="button" onClick={load} className="fl-btn-secondary">
            {tCommon('retry')}
          </button>
        </div>
      ) : userLanguages.length === 0 ? (
        <div className="border-fl-border bg-fl-surface border px-6 py-10 text-center">
          <p className="text-fl-muted-2 font-mono text-sm">
            {t('noLanguages')}
          </p>
        </div>
      ) : (
        <div className="space-y-3">
          {[...userLanguages]
            .sort((a, b) =>
              tTarget(a.target_language).localeCompare(
                tTarget(b.target_language)
              )
            )
            .map((ulang) => {
              const lang = getLanguageByCode(ulang.target_language)
              const isActive = ulang.is_active
              const plan = ulang.plan
              const progress = ulang.progress

              return (
                <div
                  key={ulang.target_language}
                  className={`bg-fl-surface border p-5 ${
                    isActive ? 'border-fl-accent/50' : 'border-fl-border'
                  }`}
                >
                  {/* Top row: flag + name + status */}
                  <div className="mb-3 flex items-center gap-3">
                    {lang && (
                      <Image
                        src={lang.flagPath}
                        alt={lang.code}
                        width={28}
                        height={20}
                        className="shrink-0 object-cover"
                      />
                    )}
                    <span className="text-fl-fg flex-1 font-mono text-sm font-bold">
                      {tTarget(ulang.target_language)}
                    </span>
                    {isActive ? (
                      <span className="text-fl-label bg-fl-accent/20 text-fl-accent px-2 py-0.5 font-mono text-xs tracking-widest uppercase">
                        {t('activeLanguage')}
                      </span>
                    ) : plan?.cefr_level ? (
                      <span className="text-fl-label text-fl-muted-2 font-mono tracking-widest uppercase">
                        {plan.cefr_level}
                      </span>
                    ) : null}
                  </div>

                  {/* Stats */}
                  {plan && (
                    <div className="text-fl-muted-1 mb-3 flex flex-wrap gap-x-6 gap-y-1 font-mono text-xs">
                      <span>
                        {t('levelLabel')}: {plan.cefr_level ?? '—'}
                      </span>
                      <span>
                        {t('progressLabel')}: {plan.completion_pct}%
                      </span>
                      {progress && (
                        <>
                          <span>
                            {t('xpLabel')}:{' '}
                            {progress.total_xp.toLocaleString(locale)}
                          </span>
                          <span>
                            {t('streakLabel')}: {progress.current_streak}d
                          </span>
                          <span>
                            {t('lessonsLabel')}: {progress.lessons_completed}
                          </span>
                        </>
                      )}
                    </div>
                  )}

                  {/* Actions */}
                  <div className="flex flex-wrap items-center gap-2">
                    {isActive ? (
                      <Link href="/plan" className="fl-btn-text fl-btn-compact">
                        {t('viewDetails')} →
                      </Link>
                    ) : (
                      <>
                        <button
                          onClick={() => handleSwitch(ulang)}
                          disabled={blocked}
                          aria-busy={switchingCode === ulang.target_language}
                          className="fl-btn-secondary fl-btn-compact"
                        >
                          {switchingCode === ulang.target_language
                            ? tCommon('loading')
                            : t('switchTo')}
                        </button>
                        {hasMultiple && (
                          <button
                            onClick={() => setDeleteTarget(ulang)}
                            disabled={blocked}
                            aria-label={`${t('removeLanguage')}: ${tTarget(ulang.target_language)}`}
                            className="fl-btn-danger-outline fl-btn-compact"
                          >
                            {t('removeLanguage')}
                          </button>
                        )}
                      </>
                    )}
                  </div>
                </div>
              )
            })}
        </div>
      )}

      {/* Add language modal */}
      <Modal
        open={addModalOpen}
        onClose={() => setAddModalOpen(false)}
        size="list"
        initialFocus={addTitleRef}
        finalFocus={addTriggerRef}
        busy={adding}
      >
        <header className="border-fl-border shrink-0 border-b p-5 sm:p-6">
          <ModalTitle
            ref={addTitleRef}
            tabIndex={-1}
            className="text-fl-fg text-xl font-semibold outline-none"
          >
            {t('selectLanguage')}
          </ModalTitle>
        </header>
        <div className="fl-modal-body p-5 sm:p-6">
          <fieldset
            disabled={blocked || addError === 'unconfirmed'}
            aria-label={t('selectLanguage')}
          >
            <TargetLanguageSelector
              value={addingCode}
              onChange={(code) => {
                setAddingCode(code)
                setAddError(null)
              }}
              availableCodes={unusedCodes}
            />
          </fieldset>
        </div>
        <footer className="border-fl-border shrink-0 space-y-3 border-t px-5 py-4 sm:px-6">
          {addError && (
            <p role="alert" className="text-fl-error-fg text-sm">
              {tCommon('errorMessage')}
            </p>
          )}
          <div className="flex flex-wrap justify-end gap-2">
            <ModalClose disabled={adding} className="fl-btn-secondary">
              {tCommon('cancel')}
            </ModalClose>
            <button
              onClick={handleAdd}
              disabled={
                addError === 'unconfirmed'
                  ? unavailable
                  : blocked || !unusedCodes.includes(addingCode)
              }
              aria-busy={adding}
              className="fl-btn-primary"
            >
              {addError ? tCommon('retry') : t('addLanguage')}
            </button>
          </div>
        </footer>
      </Modal>

      {/* Delete confirmation */}
      <ConfirmDialog
        open={deleteTarget !== null && (deleting || (!blocked && canRemove))}
        title={t('removeConfirmTitle', {
          language: deleteTarget ? tTarget(deleteTarget.target_language) : '',
        })}
        message={t('removeConfirmMessage')}
        confirmLabel={t('removeConfirmButton')}
        danger
        confirming={deleting}
        onConfirm={handleDelete}
        onCancel={() => setDeleteTarget(null)}
      />
    </>
  )
}
