'use client'

import { useTranslations } from 'next-intl'
import { AppearanceSection } from '@/components/settings/AppearanceSection'
import { LanguagePreference } from '@/components/settings/LanguagePreference'
import { SettingsSections } from '@/components/settings/SettingsSections'
import { useLegacySettingsLink } from '@/hooks/useLegacySettingsLink'

const oldSections = new Map([
  ['#languages', '/settings/studies#languages'],
  ['#lingu', '/settings/studies#conversation'],
  ['#memories', '/settings/account#memories'],
])

export default function PreferencesPage() {
  const t = useTranslations('settings')
  useLegacySettingsLink(oldSections)

  return (
    <SettingsSections
      sections={[
        {
          id: 'interface',
          title: t('uiLocale'),
          content: <LanguagePreference field="ui_locale" />,
        },
        {
          id: 'native-language',
          title: t('nativeLanguage'),
          content: <LanguagePreference field="native_language" />,
        },
        {
          id: 'theme',
          title: t('theme'),
          content: <AppearanceSection title={t('theme')} />,
        },
      ]}
    />
  )
}
