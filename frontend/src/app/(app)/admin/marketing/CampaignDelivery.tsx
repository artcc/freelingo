import { useEffect, useEffectEvent, useRef, useState } from 'react'
import { useTranslations } from 'next-intl'

import { NATIVE_LANGUAGES } from '@/lib/locales'
import {
  MarketingRequestError,
  readCampaign,
  type Campaign,
  type Language,
  type RequestMarketing,
} from './marketing'
import styles from './marketing.module.css'

function untouched(campaign: Campaign | null) {
  return (
    campaign !== null &&
    !campaign.running &&
    !campaign.stopped &&
    Object.values(campaign.lots).every((lot) => lot.status === 'pending')
  )
}

export function CampaignDelivery({
  id,
  initial,
  enabled,
  request,
  onNew,
  onDiscarded,
}: {
  id: string
  initial: Campaign | null
  enabled: boolean
  request: RequestMarketing
  onNew: () => void
  onDiscarded: () => void
}) {
  const t = useTranslations('admin.marketingPanel')
  const languageName = useTranslations('languages')
  const [campaign, setCampaign] = useState(initial)
  const [open, setOpen] = useState(initial !== null)
  const [selected, setSelected] = useState<Language[]>([])
  const [sync, setSync] = useState<'ready' | 'loading' | 'error' | 'expired'>(
    initial ? 'ready' : 'loading'
  )
  const [actionError, setActionError] = useState<'failed' | Language[] | null>(
    null
  )
  const [action, setAction] = useState<'send' | 'discard' | null>(null)
  const [refresh, setRefresh] = useState(0)
  const lock = useRef(false)
  const discardUncertain = useRef(false)
  const confirmDiscard = useEffectEvent(onDiscarded)
  const dialogRef = useRef<HTMLDialogElement>(null)
  const openButton = useRef<HTMLButtonElement>(null)
  const path = `/campaigns/${encodeURIComponent(id)}`
  const sending = action === 'send'
  const readError = sync === 'error' || sync === 'expired'

  useEffect(() => {
    if (!open) return
    const dialog = dialogRef.current
    const opener = openButton.current
    dialog?.showModal()
    return () => {
      dialog?.close()
      opener?.focus()
    }
  }, [open])

  useEffect(() => {
    if (initial && !initial.running && refresh === 0 && !sending) return
    let active = true
    let timer: ReturnType<typeof setTimeout>
    async function readStatus() {
      try {
        const status = readCampaign(await request(path), id)
        if (!active) return
        discardUncertain.current = false
        setCampaign(status)
        setSync('ready')
        setActionError((error) => {
          if (!Array.isArray(error)) return error
          const confirmed = error.every((locale) => {
            const lot = status.lots[locale]
            return lot && lot.status !== 'pending'
          })
          return confirmed ? null : error
        })
        if (status.running || sending) timer = setTimeout(readStatus, 1500)
      } catch (error) {
        if (!active) return
        if (
          discardUncertain.current &&
          error instanceof MarketingRequestError &&
          error.status === 404
        ) {
          // A lost DELETE response is reconciled by observing its postcondition.
          confirmDiscard()
          return
        }
        if (
          error instanceof MarketingRequestError &&
          [404, 410, 422].includes(error.status)
        ) {
          setSync('expired')
        } else {
          setSync('error')
          timer = setTimeout(readStatus, 3000)
        }
      }
    }
    if (sending) timer = setTimeout(readStatus, 1500)
    else void readStatus()
    return () => {
      active = false
      clearTimeout(timer)
    }
  }, [id, initial, path, refresh, request, sending])

  const lots = NATIVE_LANGUAGES.flatMap((code) => {
    const lot = campaign?.lots[code]
    return lot && lot.total > 0 ? [{ code, ...lot }] : []
  })
  const pending = lots.filter(
    (lot) => lot.status === 'pending' && lot.total > lot.failed
  )
  const selection = pending.filter((lot) => selected.includes(lot.code))
  const count = selection.reduce((sum, lot) => sum + lot.total - lot.failed, 0)
  const blocked =
    !enabled || sync !== 'ready' || action !== null || campaign?.running

  async function send() {
    if (lock.current || blocked || !count) return
    lock.current = true
    setAction('send')
    setActionError(null)
    setSelected([])
    const locales = selection.map((lot) => lot.code)
    try {
      const status = readCampaign(
        await request(`${path}/send`, 'POST', { locales }),
        id
      )
      setCampaign(status)
    } catch (error) {
      // The send endpoint uses 503 for disabled delivery. Explicit refusals
      // remain failures even if another tab later sends the same locales.
      const rejected =
        error instanceof MarketingRequestError &&
        (error.status < 500 || error.status === 503)
      setActionError(rejected ? 'failed' : locales)
    } finally {
      // The POST may have reached the server even when its response was lost.
      // Confirm its outcome on the same campaign before enabling another send.
      setSync('loading')
      setRefresh((value) => value + 1)
      setAction(null)
      lock.current = false
    }
  }

  function reopen() {
    setSelected([])
    setSync('loading')
    setRefresh((value) => value + 1)
    setOpen(true)
  }

  async function discard() {
    if (lock.current || sync !== 'ready' || !untouched(campaign)) return
    lock.current = true
    setAction('discard')
    setActionError(null)
    try {
      await request(path, 'DELETE')
      onDiscarded()
    } catch (error) {
      discardUncertain.current =
        !(error instanceof MarketingRequestError) ||
        error.status === 404 ||
        error.status >= 500
      setActionError('failed')
      setSync('loading')
      setRefresh((value) => value + 1)
    } finally {
      lock.current = false
      setAction(null)
    }
  }

  const canDiscard = sync !== 'expired' && untouched(campaign)
  const canReturnToDraft =
    initial !== null && (canDiscard || sync === 'expired')
  const leaveCampaign = canReturnToDraft ? onDiscarded : onNew
  return (
    <div className="space-y-3">
      <div className="flex flex-wrap gap-3">
        <button
          ref={openButton}
          className={`${styles.button} ${styles.primary}`}
          disabled={action === 'discard'}
          onClick={reopen}
        >
          {t('openSend')}
        </button>
        <button
          className={styles.button}
          disabled={
            action !== null ||
            (sync !== 'expired' && (sync !== 'ready' || campaign?.running))
          }
          onClick={canDiscard ? discard : leaveCampaign}
        >
          {t(canReturnToDraft ? 'backToDraft' : 'newCampaign')}
        </button>
      </div>
      {!open && (readError || actionError) && (
        <p role="alert" className="text-fl-error-fg text-xs">
          {t('error')}
        </p>
      )}
      {open && (
        <dialog
          ref={dialogRef}
          className={styles.dialog}
          aria-labelledby="campaign-title"
          onCancel={(event) => {
            event.preventDefault()
            setOpen(false)
          }}
        >
          <div className="space-y-4 p-5">
            <header className="flex items-center justify-between gap-4">
              <h2
                id="campaign-title"
                className="text-fl-label text-fl-muted-2 tracking-widest uppercase"
              >
                {t('modalTitle')}
              </h2>
              <button className={styles.button} onClick={() => setOpen(false)}>
                {t('close')}
              </button>
            </header>
            {(readError || actionError) && (
              <p role="alert" className="text-fl-error-fg text-xs">
                {t('error')}
              </p>
            )}
            <div role="status" className="text-fl-muted-1 text-xs">
              {sync === 'loading' && <p>{t('loading')}</p>}
              {(sending || campaign?.running) && <p>{t('sending')}</p>}
              {campaign?.stopped && <p>{t('stopped')}</p>}
            </div>
            {campaign && !lots.length && <p>{t('empty')}</p>}
            {lots.length > 0 && (
              <>
                <label className="flex items-center gap-3 font-semibold">
                  <input
                    type="checkbox"
                    disabled={blocked || !pending.length}
                    checked={
                      pending.length > 0 && selection.length === pending.length
                    }
                    ref={(element) => {
                      if (element) {
                        element.indeterminate =
                          selection.length > 0 &&
                          selection.length < pending.length
                      }
                    }}
                    onChange={(e) =>
                      setSelected(
                        e.target.checked ? pending.map((lot) => lot.code) : []
                      )
                    }
                  />
                  {t('selectAll')}
                </label>
                <ul className="divide-fl-border border-fl-border divide-y border-y">
                  {lots.map((lot) => {
                    const { code } = lot
                    return (
                      <li key={code} className="py-2">
                        <label className="flex items-center gap-3">
                          <input
                            type="checkbox"
                            aria-label={languageName(code)}
                            aria-describedby={`status-${code} progress-${code}`}
                            checked={selection.includes(lot)}
                            disabled={blocked || !pending.includes(lot)}
                            onChange={(e) => {
                              const checked = e.target.checked
                              setSelected((previous) =>
                                checked
                                  ? [...previous, code]
                                  : previous.filter((item) => item !== code)
                              )
                            }}
                          />
                          <span className="min-w-0 flex-1">
                            {languageName(code)}
                          </span>
                          <span
                            id={`status-${code}`}
                            className="text-fl-label text-fl-muted-2 tracking-widest uppercase"
                          >
                            {t(lot.status)}
                          </span>
                        </label>
                        <p
                          id={`progress-${code}`}
                          className="text-fl-muted-1 ms-6 text-xs tabular-nums"
                        >
                          {t('progress', {
                            accepted: lot.accepted,
                            failed: lot.failed,
                            total: lot.total,
                          })}
                        </p>
                      </li>
                    )
                  })}
                </ul>
              </>
            )}
            <button
              className={`${styles.button} ${styles.primary}`}
              disabled={blocked || !count}
              onClick={send}
            >
              {t('confirmSend', { count })}
            </button>
          </div>
        </dialog>
      )}
    </div>
  )
}
