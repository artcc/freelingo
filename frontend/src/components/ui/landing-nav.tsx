'use client'

import { useEffect, useState } from 'react'
import Link from 'next/link'
import Image from 'next/image'
import { Menu, X } from 'lucide-react'
import { useTranslations } from 'next-intl'
import { useLandingSubscription } from '@/hooks/useLandingSubscription'

const sectionIds = ['features', 'apps', 'reviews', 'pricing', 'faq'] as const

function useCurrentSection() {
  const [current, setCurrent] = useState<string>()

  useEffect(() => {
    function update() {
      const marker = Math.max(100, Math.min(window.innerHeight / 3, 240))
      const atEnd =
        window.scrollY > 0 &&
        window.scrollY + window.innerHeight >=
          document.documentElement.scrollHeight - 1

      // The final section may be too short to reach the reading position.
      if (atEnd) {
        setCurrent('faq')
        return
      }
      setCurrent(
        sectionIds.find((id) => {
          const rect = document.getElementById(id)?.getBoundingClientRect()
          return rect && rect.top <= marker && rect.bottom > marker
        })
      )
    }

    update()
    window.addEventListener('scroll', update, { passive: true })
    window.addEventListener('resize', update)
    const observer =
      typeof ResizeObserver !== 'undefined' ? new ResizeObserver(update) : null
    observer?.observe(document.body)
    return () => {
      window.removeEventListener('scroll', update)
      window.removeEventListener('resize', update)
      observer?.disconnect()
    }
  }, [])

  return current
}

interface LandingNavProps {
  hasSession: boolean
  stripeEnabled: boolean
  navFeatures: string
  navApps: string
  navReviews: string
  navPricing: string
  navFAQ: string
  showReviews: boolean
  signIn: string
  dashboard: string
}

export function LandingNav({
  hasSession,
  stripeEnabled,
  navFeatures,
  navApps,
  navReviews,
  navPricing,
  navFAQ,
  showReviews,
  signIn,
  dashboard,
}: LandingNavProps) {
  const tCommon = useTranslations('common')
  const [open, setOpen] = useState(false)
  const current = useCurrentSection()
  const lookup = useLandingSubscription(stripeEnabled && hasSession)
  const showPricing =
    stripeEnabled && (!hasSession || lookup?.subscribed === false)

  const labels = {
    features: navFeatures,
    apps: navApps,
    reviews: showReviews ? navReviews : null,
    pricing: showPricing ? navPricing : null,
    faq: navFAQ,
  }
  const links = (
    <>
      {sectionIds.map((id) =>
        labels[id] ? (
          <a
            key={id}
            href={`#${id}`}
            aria-current={current === id ? 'location' : undefined}
            onClick={() => setOpen(false)}
            className="fl-btn-text fl-btn-compact aria-[current=location]:text-fl-accent justify-start aria-[current=location]:underline aria-[current=location]:decoration-2 aria-[current=location]:underline-offset-4"
          >
            {labels[id]}
          </a>
        ) : null
      )}
      <Link
        href={hasSession ? '/dashboard' : '/login'}
        onClick={() => setOpen(false)}
        className="fl-btn-secondary fl-btn-compact"
      >
        {hasSession ? dashboard : signIn}
      </Link>
    </>
  )

  return (
    <nav className="border-fl-border bg-fl-bg/80 sticky top-0 z-10 border-b backdrop-blur-sm">
      <div className="mx-auto flex h-14 max-w-6xl items-center justify-between px-6">
        <div className="flex items-center gap-3">
          <Image src="/logo.png" alt="FreeLingo" width={28} height={28} />
          <span className="text-fl-fg font-code text-sm font-bold tracking-widest uppercase">
            FreeLingo
          </span>
        </div>

        {/* Desktop links */}
        <div className="hidden items-center gap-2 lg:flex">{links}</div>

        {/* Mobile hamburger */}
        <button
          onClick={() => setOpen(!open)}
          className="fl-btn-icon lg:hidden"
          aria-expanded={open}
          aria-controls="landing-mobile-navigation"
          aria-label={open ? tCommon('closeMenu') : tCommon('openMenu')}
        >
          {open ? <X className="h-5 w-5" /> : <Menu className="h-5 w-5" />}
        </button>
      </div>

      {/* Mobile dropdown */}
      <div
        id="landing-mobile-navigation"
        className={`border-fl-border bg-fl-bg absolute inset-x-0 top-full max-h-[calc(100dvh-3.5rem)] flex-col overflow-y-auto border-b px-6 pb-5 lg:hidden ${open ? 'flex' : 'hidden'}`}
      >
        {open && links}
      </div>
    </nav>
  )
}
