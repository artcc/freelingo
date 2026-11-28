import { useTranslations } from 'next-intl'
import { Check } from 'lucide-react'

export function PremiumBenefits() {
  const t = useTranslations('premiumOffer')

  return (
    <div className="space-y-3">
      <div>
        <h3 className="text-fl-fg text-lg font-semibold">
          {t('benefitsTitle')}
        </h3>
        <p className="text-fl-muted-1 mt-1 text-sm leading-relaxed">
          {t('benefitsDescription')}
        </p>
      </div>
      <ul className="grid gap-3 sm:grid-cols-2">
        {[
          'benefitsVoice',
          'benefitsChat',
          'benefitsComprehension',
          'benefitsLessonsGames',
          'benefitsLanguages',
        ].map((benefit) => (
          <li
            key={benefit}
            className="text-fl-muted-1 flex items-start gap-2 text-sm leading-relaxed"
          >
            <Check
              className="text-fl-accent mt-0.5 h-4 w-4 shrink-0"
              aria-hidden="true"
            />
            <span>{t(benefit)}</span>
          </li>
        ))}
      </ul>
      <p className="text-fl-muted-2 text-sm leading-relaxed">
        {t('generalLimits')}
      </p>
    </div>
  )
}
