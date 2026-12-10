'use client'

import { useTranslations } from 'next-intl'
import { useThemeStore } from '@/store/theme'
import { trackBrowserEvent } from '@/lib/analytics'

export function AppearanceSection({ title }: { title?: string } = {}) {
  const t = useTranslations('settings')
  const theme = useThemeStore((s) => s.theme)
  const setTheme = useThemeStore((s) => s.setTheme)

  return (
    <div className="border-fl-border bg-fl-surface border p-6">
      <div className="border-fl-border mb-5 flex items-center gap-2 border-b pb-4">
        <span className="text-fl-label text-fl-muted-2">●</span>
        <span className="text-fl-label text-fl-muted-2 font-mono tracking-widest uppercase">
          {title ?? t('sectionAppearance')}
        </span>
      </div>
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <p className="text-fl-fg font-mono text-xs tracking-wide">
            {t('theme')}
          </p>
          <p className="text-fl-label text-fl-muted-2 mt-0.5 font-mono">
            {theme === 'dark'
              ? t('darkActive')
              : theme === 'light'
                ? t('lightActive')
                : t('systemActive')}
          </p>
        </div>
        <div
          className="flex flex-wrap gap-1"
          role="group"
          aria-label={t('theme')}
        >
          {(['system', 'dark', 'light'] as const).map((opt) => (
            <button
              key={opt}
              type="button"
              aria-pressed={theme === opt}
              onClick={() => {
                if (theme !== opt) trackBrowserEvent('appearance_changed')
                setTheme(opt)
              }}
              className="fl-btn-secondary"
            >
              {theme === opt && <span aria-hidden="true">✓</span>}
              {opt === 'system'
                ? t('themeSystem')
                : opt === 'dark'
                  ? t('themeDark')
                  : t('themeLight')}
            </button>
          ))}
        </div>
      </div>
    </div>
  )
}
