'use client'

import { Bot, Globe2 } from 'lucide-react'
import { useLocale, useTranslations } from 'next-intl'
import { useAuthStore } from '@/store/auth'
import { useThemeStore } from '@/store/theme'
import { SettingsActionCard } from './SettingsShell'

const themeLabels = {
  system: 'themeSystem',
  dark: 'themeDark',
  light: 'themeLight',
} as const

export function SummarySection() {
  const t = useTranslations('settings')
  const tLang = useTranslations('languages')
  const locale = useLocale()
  const user = useAuthStore((s) => s.user)
  const theme = useThemeStore((s) => s.theme)
  const details = [
    { label: t('sectionAccount'), value: user?.displayName || user?.username },
    { label: t('uiLocale'), value: tLang(locale) },
    { label: t('theme'), value: t(themeLabels[theme]) },
  ]
  const shortcuts = [
    {
      href: '/settings/studies#languages',
      label: t('languagesManage'),
      description: t('sectionLanguages'),
      icon: Globe2,
    },
    {
      href: '/settings/account#memories',
      label: t('memoryManage'),
      description: t('sectionMemory'),
      icon: Bot,
    },
  ].sort((a, b) => a.label.localeCompare(b.label, locale))

  return (
    <>
      <dl className="border-fl-border bg-fl-surface grid gap-4 border p-5 sm:grid-cols-3">
        {details.map(({ label, value }) =>
          value ? (
            <div key={label} className="min-w-0">
              <dt className="text-fl-muted-2 text-xs">{label}</dt>
              <dd className="text-fl-fg mt-1 text-sm font-medium wrap-break-word">
                {value}
              </dd>
            </div>
          ) : null
        )}
      </dl>
      <div className="grid gap-3 md:grid-cols-2">
        {shortcuts.map((shortcut) => (
          <SettingsActionCard key={shortcut.href} {...shortcut} />
        ))}
      </div>
    </>
  )
}
