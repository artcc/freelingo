import { useRef, useState } from 'react'
import { useLocale, useTranslations } from 'next-intl'

import { AdminPanel } from '@/components/admin/AdminShell'
import { NATIVE_LANGUAGES } from '@/lib/locales'
import {
  bodyLimit,
  complete,
  limitText,
  readCampaign,
  record,
  subjectLimit,
  validMessage,
  type Campaign,
  type Language,
  type Message,
  type RequestMarketing,
  type Translations,
} from './marketing'
import styles from './marketing.module.css'

const blank = { subject: '', body: '' }

function MessageFields({
  value,
  language,
  readOnly,
  onChange,
}: {
  value: Message
  language: Language
  readOnly: boolean
  onChange: (value: Message) => void
}) {
  const t = useTranslations('admin.marketingPanel')
  function update(field: keyof Message, text: string) {
    const limited = limitText(
      text,
      field === 'subject' ? subjectLimit : bodyLimit
    )
    if (!readOnly && limited !== value[field]) {
      onChange({ ...value, [field]: limited })
    }
  }
  return (
    <>
      <label className={styles.field}>
        <span className="text-fl-muted-2 text-xs tracking-widest uppercase">
          {t('subject')}
        </span>
        <input
          lang={language}
          readOnly={readOnly}
          value={value.subject}
          onChange={(e) => update('subject', e.target.value)}
        />
      </label>
      <label className={styles.field}>
        <span className="text-fl-muted-2 text-xs tracking-widest uppercase">
          {t('body')}
        </span>
        <textarea
          lang={language}
          readOnly={readOnly}
          rows={6}
          value={value.body}
          onChange={(e) => update('body', e.target.value)}
        />
      </label>
    </>
  )
}

export function MarketingEditor({
  request,
  canPrepare,
  initialLocale,
  frozen,
  onPrepared,
}: {
  request: RequestMarketing
  canPrepare: boolean
  initialLocale: Language
  frozen: boolean
  onPrepared: (campaign: Campaign) => void
}) {
  const t = useTranslations('admin.marketingPanel')
  const languageName = useTranslations('languages')
  const locale = useLocale()
  const [sourceLocale, setSourceLocale] = useState(initialLocale)
  const [source, setSource] = useState<Message>(blank)
  const [translations, setTranslations] = useState<Translations | null>(null)
  const [reviewLocale, setReviewLocale] = useState(initialLocale)
  const [preview, setPreview] = useState<{
    subject: string
    html: string
  } | null>(null)
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState(false)
  const lock = useRef(false)
  const options = [...NATIVE_LANGUAGES]
    .sort((a, b) => languageName(a).localeCompare(languageName(b), locale))
    .map((code) => (
      <option key={code} value={code}>
        {languageName(code)}
      </option>
    ))
  const review = translations?.[reviewLocale] ?? source

  function changeSource(value: Message, language = sourceLocale) {
    setSource(value)
    setSourceLocale(language)
    setTranslations(null)
    setReviewLocale(language)
    setPreview(null)
    setError(false)
  }

  async function perform(action: () => Promise<void>) {
    if (lock.current) return
    lock.current = true
    setBusy(true)
    setError(false)
    try {
      await action()
    } catch {
      setError(true)
    } finally {
      lock.current = false
      setBusy(false)
    }
  }

  async function translate() {
    const data = await request('/translate', 'POST', {
      source_locale: sourceLocale,
      ...source,
    })
    if (!record(data) || !complete(data.translations)) {
      throw new Error('Invalid translations')
    }
    setTranslations(data.translations)
    setReviewLocale(sourceLocale)
    setPreview(null)
  }

  async function showPreview() {
    const data = await request('/preview', 'POST', {
      locale: reviewLocale,
      ...review,
    })
    if (
      !record(data) ||
      typeof data.subject !== 'string' ||
      typeof data.html !== 'string'
    ) {
      throw new Error('Invalid preview')
    }
    setPreview({ subject: data.subject, html: data.html })
  }

  async function prepare() {
    if (frozen || !canPrepare || !complete(translations)) return
    const data = await request('/campaigns', 'POST', {
      source_locale: sourceLocale,
      translations,
    })
    onPrepared(readCampaign(data))
  }

  return (
    <fieldset disabled={busy} aria-busy={busy} className="min-w-0 space-y-4">
      <div
        className={`grid items-start gap-4 ${translations ? 'lg:grid-cols-2' : ''}`}
      >
        <AdminPanel title={t('source')}>
          <div className="space-y-4 p-5">
            <label className={styles.field}>
              <span className="text-fl-muted-2 text-xs tracking-widest uppercase">
                {t('source')}
              </span>
              <select
                className="text-xs"
                value={sourceLocale}
                disabled={frozen}
                onChange={(e) => {
                  const language = e.target.value as Language
                  changeSource(translations?.[language] ?? source, language)
                }}
              >
                {options}
              </select>
            </label>
            <MessageFields
              value={source}
              language={sourceLocale}
              readOnly={frozen}
              onChange={changeSource}
            />
            {!frozen && (
              <button
                className={`${styles.button} ${styles.translate}`}
                disabled={!validMessage(source)}
                onClick={() => perform(translate)}
              >
                {t('translate')}
              </button>
            )}
          </div>
        </AdminPanel>
        {translations && (
          <AdminPanel title={t('translations')}>
            <div className="space-y-4 p-5">
              <label className={styles.field}>
                <span className="text-fl-muted-2 text-xs tracking-widest uppercase">
                  {t('translations')}
                </span>
                <select
                  className="text-xs"
                  value={reviewLocale}
                  onChange={(e) => {
                    setReviewLocale(e.target.value as Language)
                    setPreview(null)
                  }}
                >
                  {options}
                </select>
              </label>
              <MessageFields
                value={review}
                language={reviewLocale}
                readOnly={frozen || reviewLocale === sourceLocale}
                onChange={(value) => {
                  setTranslations({ ...translations, [reviewLocale]: value })
                  setPreview(null)
                }}
              />
            </div>
          </AdminPanel>
        )}
      </div>
      <div className="flex flex-wrap items-center gap-3">
        <button
          className={styles.button}
          disabled={!validMessage(review)}
          onClick={() => perform(showPreview)}
        >
          {t('preview')}
        </button>
        {!frozen && (
          <button
            className={`${styles.button} ${styles.primary}`}
            disabled={!canPrepare || !complete(translations)}
            onClick={() => perform(prepare)}
          >
            {t('openSend')}
          </button>
        )}
        {busy && (
          <span role="status" className="text-fl-muted-2 text-xs">
            {t('loading')}
          </span>
        )}
      </div>
      {error && (
        <p role="alert" className="text-fl-error-fg text-xs">
          {t('error')}
        </p>
      )}
      {preview && (
        <AdminPanel title={t('preview')}>
          <div className="space-y-3 p-5">
            <p lang={reviewLocale} className="font-semibold">
              {preview.subject}
            </p>
            <iframe
              title={t('preview')}
              className="border-fl-border h-96 w-full border bg-white"
              referrerPolicy="no-referrer"
              sandbox=""
              srcDoc={preview.html}
            />
          </div>
        </AdminPanel>
      )}
    </fieldset>
  )
}
