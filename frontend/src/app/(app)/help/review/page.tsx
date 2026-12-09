import { useTranslations } from 'next-intl'
import { ReviewSection } from '@/components/settings/ReviewSection'

export default function ReviewPage() {
  const t = useTranslations('nav')

  return (
    <div className="mx-auto max-w-4xl space-y-4 p-6">
      <header className="border-fl-border border-b pb-4">
        <p className="text-fl-label text-fl-muted-2 mb-1 font-mono tracking-widest uppercase">
          {t('help')}
        </p>
        <h1 className="text-fl-fg font-mono text-2xl font-bold tracking-tight">
          {t('writeReview')}
        </h1>
      </header>
      <ReviewSection />
    </div>
  )
}
