'use client'

import Link from 'next/link'
import { usePathname } from 'next/navigation'
import { useLocale, useTranslations } from 'next-intl'
import {
  ChartNoAxesColumn,
  LayoutDashboard,
  Mail,
  MessageSquareText,
  Settings,
  Star,
  Users,
} from 'lucide-react'

const overview = {
  href: '/admin',
  key: 'overview',
  icon: LayoutDashboard,
} as const
const sections = [
  { href: '/admin/analytics', key: 'analytics', icon: ChartNoAxesColumn },
  { href: '/admin/users', key: 'users', icon: Users },
  { href: '/admin/feedback', key: 'feedback', icon: MessageSquareText },
  { href: '/admin/reviews', key: 'reviews', icon: Star },
  { href: '/admin/marketing', key: 'marketing', icon: Mail },
  { href: '/admin/system', key: 'system', icon: Settings },
] as const

export function AdminNav() {
  const pathname = usePathname()
  const locale = useLocale()
  const t = useTranslations('admin')
  const collator = new Intl.Collator(locale)
  const sortedSections = sections
    .map((item) => ({ ...item, label: t(item.key) }))
    .sort((a, b) => collator.compare(a.label, b.label))
  const items = [{ ...overview, label: t(overview.key) }, ...sortedSections]

  return (
    <div className="border-fl-border bg-fl-surface flex flex-wrap items-center gap-1 border p-1">
      {items.map((item) => {
        const Icon = item.icon
        const active =
          pathname === item.href ||
          (item.href !== '/admin' && pathname.startsWith(`${item.href}/`))
        return (
          <Link
            key={item.href}
            href={item.href}
            prefetch={item.href === '/admin/analytics' ? false : undefined}
            aria-current={active ? 'page' : undefined}
            className={`flex min-h-9 items-center gap-2 px-3 py-2 font-mono text-xs tracking-widest uppercase transition-colors ${
              active
                ? 'bg-fl-bg text-fl-fg border-fl-accent border-l-2'
                : 'text-fl-muted-2 hover:bg-fl-bg hover:text-fl-fg border-l-2 border-transparent'
            }`}
          >
            <Icon className="size-3.5" aria-hidden="true" />
            {item.label}
          </Link>
        )
      })}
    </div>
  )
}
