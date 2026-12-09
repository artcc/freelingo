'use client'

import type { ReactNode } from 'react'
import { useLocale } from 'next-intl'
import { useAuthStore } from '@/store/auth'

interface Section {
  id: string
  title: string
  content: ReactNode
}

export function SettingsSections({ sections }: { sections: Section[] }) {
  const locale = useLocale()
  const sessionVersion = useAuthStore((s) => s.sessionVersion)
  const userId = useAuthStore((s) => s.user?.id)
  if (userId === undefined) return null

  const collator = new Intl.Collator(locale)
  const sorted = [...sections].sort((a, b) =>
    collator.compare(a.title, b.title)
  )
  return (
    <div key={`${sessionVersion}:${userId}`} className="space-y-4">
      {sorted.map(({ id, title, content }) => (
        <section key={id} id={id} aria-label={title} className="space-y-3">
          {content}
        </section>
      ))}
    </div>
  )
}
