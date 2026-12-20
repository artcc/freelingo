'use client'

import { useEffect } from 'react'
import Link from 'next/link'
import Image from 'next/image'
import { useTranslations } from 'next-intl'
import { useSearchParams } from 'next/navigation'
import { useConfigStore } from '@/store/config'
import { checkoutNavigationHref } from '@/lib/checkout-navigation'

export default function PrivacyPage() {
  const t = useTranslations('legal.privacy')
  const tCommon = useTranslations('common')
  const searchParams = useSearchParams()
  const allowRegistration = useConfigStore((s) => s.allowRegistration)
  const loadConfig = useConfigStore((s) => s.load)
  const tRegister = useTranslations('auth.register')
  const invite = searchParams.get('invite')
  const selectedPlan = searchParams.get('plan')
  const from = searchParams.get('from')
  const isFromSettings = from === 'settings'
  const isFromRegister = from === 'register'
  const isFromLanding = from === 'landing'

  useEffect(() => {
    if (isFromRegister) void loadConfig()
  }, [isFromRegister, loadConfig])
  const backHref = isFromSettings
    ? '/settings/account#privacy'
    : isFromRegister
      ? checkoutNavigationHref(
          allowRegistration || invite ? '/register' : '/login',
          selectedPlan,
          invite
        )
      : isFromLanding
        ? '/'
        : '/'
  const backLabel = isFromSettings
    ? t('linkBackSettings')
    : isFromRegister
      ? allowRegistration || invite
        ? t('linkBack')
        : tRegister('login')
      : tCommon('back')
  const termsHref = isFromSettings
    ? '/terms?from=settings'
    : isFromRegister
      ? checkoutNavigationHref('/terms', selectedPlan, invite)
      : isFromLanding
        ? '/terms?from=landing'
        : '/terms'
  const s2Items = [
    t('s2i1'),
    t('s2i2'),
    t('s2i3'),
    t('s2i4'),
    t('s2i5'),
    t('s2i6'),
    t('s2i7'),
    t('s2i8'),
    t('s2i9'),
    t('s2i10'),
  ]
  const s3Items = [
    t('s3i1'),
    t('s3i2'),
    t('s3i3'),
    t('s3i4'),
    t('s3i5'),
    t('s3i6'),
    t('s3i7'),
  ]

  return (
    <div>
      <div className="mb-10 flex flex-col items-center">
        <Link href="/">
          <Image
            src="/logo.png"
            alt="FreeLingo"
            width={48}
            height={48}
            className="mb-3"
          />
        </Link>
        <p className="text-fl-fg font-code text-xl font-bold tracking-widest uppercase">
          FreeLingo
        </p>
        <p className="text-fl-caption text-fl-muted-2 mt-1 font-mono tracking-widest uppercase">
          {tCommon('tagline')}
        </p>
      </div>

      <div className="border-fl-border bg-fl-surface space-y-8 border p-8">
        <div className="border-fl-border flex items-center gap-2 border-b pb-4">
          <span className="text-fl-label text-fl-muted-2">●</span>
          <h1 className="text-fl-muted-2 font-mono text-xs tracking-widest uppercase">
            {t('pageTitle')}
          </h1>
        </div>

        <p className="text-fl-hint text-fl-muted-2 font-mono tracking-wide">
          {t('updated')}
        </p>

        <section className="space-y-3">
          <h2 className="text-fl-fg font-mono text-sm font-bold tracking-widest uppercase">
            {t('s1Title')}
          </h2>
          <p className="text-fl-fg-2 font-mono text-sm leading-relaxed">
            {t('s1Body')}
          </p>
        </section>

        <section className="space-y-3">
          <h2 className="text-fl-fg font-mono text-sm font-bold tracking-widest uppercase">
            {t('s2Title')}
          </h2>
          <p className="text-fl-fg-2 font-mono text-sm leading-relaxed">
            {t('s2Intro')}
          </p>
          <ul className="space-y-1 pl-4">
            {s2Items.map((item) => (
              <li
                key={item}
                className="text-fl-fg-2 flex gap-2 font-mono text-sm leading-relaxed"
              >
                <span className="text-fl-muted-2 flex-shrink-0">—</span>
                <span>{item}</span>
              </li>
            ))}
          </ul>
        </section>

        <section className="space-y-3">
          <h2 className="text-fl-fg font-mono text-sm font-bold tracking-widest uppercase">
            {t('s3Title')}
          </h2>
          <p className="text-fl-fg-2 font-mono text-sm leading-relaxed">
            {t('s3Intro')}
          </p>
          <ul className="space-y-1 pl-4">
            {s3Items.map((item) => (
              <li
                key={item}
                className="text-fl-fg-2 flex gap-2 font-mono text-sm leading-relaxed"
              >
                <span className="text-fl-muted-2 flex-shrink-0">—</span>
                <span>{item}</span>
              </li>
            ))}
          </ul>
          <p className="text-fl-fg-2 font-mono text-sm leading-relaxed">
            {t('s3Footer')}
          </p>
        </section>

        {[
          { title: t('s4Title'), paragraphs: [t('s4Body')] },
          { title: t('s5Title'), paragraphs: [t('s5Body')] },
          {
            title: t('s6Title'),
            paragraphs: [
              t('s6Body'),
              t('s6Firebase'),
              t('s6Purchases'),
              t('s6Profile'),
            ],
          },
          { title: t('s7Title'), paragraphs: [t('s7Body')] },
          { title: t('s8Title'), paragraphs: [t('s8Body')] },
          { title: t('s9Title'), paragraphs: [t('s9Body')] },
          { title: t('s10Title'), paragraphs: [t('s10Body')] },
        ].map((section) => (
          <section key={section.title} className="space-y-3">
            <h2 className="text-fl-fg font-mono text-sm font-bold tracking-widest uppercase">
              {section.title}
            </h2>
            {section.paragraphs.map((paragraph) => (
              <p
                key={paragraph}
                className="text-fl-fg-2 font-mono text-sm leading-relaxed"
              >
                {paragraph}
              </p>
            ))}
          </section>
        ))}

        <div className="border-fl-border flex flex-wrap gap-4 border-t pt-4">
          <Link href={termsHref} className="fl-btn-text">
            {t('linkTerms')}
          </Link>
          <Link href={backHref} className="fl-btn-secondary">
            {backLabel}
          </Link>
        </div>
      </div>
    </div>
  )
}
