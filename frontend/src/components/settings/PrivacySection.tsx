import Link from 'next/link'
import { useTranslations } from 'next-intl'
import { MarketingEmailSection } from '@/components/settings/MarketingEmailSection'

export function PrivacySection() {
  const t = useTranslations('settings')
  return (
    <section id="privacy" aria-label={t('sectionLegal')} className="space-y-4">
      <MarketingEmailSection />
      <div className="border-fl-border bg-fl-surface border p-6">
        <div className="border-fl-border mb-4 flex items-center gap-2 border-b pb-4">
          <span className="text-fl-label text-fl-muted-2">●</span>
          <span className="text-fl-label text-fl-muted-2 font-mono tracking-widest uppercase">
            {t('cardLegalDocuments')}
          </span>
        </div>
        <div className="flex flex-col gap-2">
          <Link
            href="/terms?from=settings"
            className="text-fl-muted-2 hover:text-fl-fg font-mono text-xs tracking-widest uppercase transition-colors"
          >
            {t('termsOfService')}
          </Link>
          <Link
            href="/privacy?from=settings"
            className="text-fl-muted-2 hover:text-fl-fg font-mono text-xs tracking-widest uppercase transition-colors"
          >
            {t('privacyPolicy')}
          </Link>
        </div>
      </div>
    </section>
  )
}
