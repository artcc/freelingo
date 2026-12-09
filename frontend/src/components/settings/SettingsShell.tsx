'use client'

import Link from 'next/link'
import { type LucideIcon } from 'lucide-react'

interface SettingsPageHeaderProps {
  title: string
  eyebrow: string
  description?: string
}

export function SettingsPageHeader({
  title,
  eyebrow,
  description,
}: SettingsPageHeaderProps) {
  return (
    <div className="flex flex-wrap items-end justify-between gap-4">
      <div className="min-w-0">
        <div className="mb-2 flex items-center gap-2">
          <span className="text-fl-label text-fl-muted-2">●</span>
          <span className="text-fl-muted-1 font-mono text-xs tracking-widest uppercase">
            {eyebrow}
          </span>
        </div>
        <h1 className="text-fl-fg font-mono text-2xl font-semibold tracking-tight">
          {title}
        </h1>
        {description && (
          <p className="text-fl-muted-3 mt-2 max-w-2xl font-mono text-sm leading-relaxed">
            {description}
          </p>
        )}
      </div>
    </div>
  )
}

export function SettingsNav({
  label,
  items,
  pathname,
}: {
  label: string
  items: { href: string; label: string; icon: LucideIcon }[]
  pathname: string
}) {
  return (
    <nav
      aria-label={label}
      className="border-fl-border bg-fl-surface flex flex-wrap items-center gap-1 border p-1"
    >
      {items.map((item) => {
        const Icon = item.icon
        const active = pathname === item.href
        return (
          <Link
            key={item.href}
            href={item.href}
            aria-current={active ? 'page' : undefined}
            className={`flex min-h-9 items-center gap-2 border-l-2 px-3 py-2 font-mono text-xs tracking-widest uppercase transition-colors ${
              active
                ? 'bg-fl-bg text-fl-fg border-fl-accent'
                : 'text-fl-muted-2 hover:bg-fl-bg hover:text-fl-fg border-transparent'
            }`}
          >
            <Icon className="size-3.5" aria-hidden="true" />
            {item.label}
          </Link>
        )
      })}
    </nav>
  )
}
