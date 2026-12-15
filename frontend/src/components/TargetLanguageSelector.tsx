'use client'

import Image from 'next/image'
import { useId } from 'react'
import { useTranslations } from 'next-intl'
import { TARGET_LANGUAGE_CATALOG } from '@/lib/target-languages'

interface Props {
  value: string
  onChange: (code: string) => void
  availableCodes: string[]
}

export default function TargetLanguageSelector({
  value,
  onChange,
  availableCodes,
}: Props) {
  const t = useTranslations('targetLanguages')
  const name = useId()

  const filtered = TARGET_LANGUAGE_CATALOG.filter((lang) =>
    availableCodes.includes(lang.code)
  ).sort((a, b) => t(a.code).localeCompare(t(b.code)))

  return (
    <div className="grid grid-cols-1 gap-2 sm:grid-cols-2">
      {filtered.map((lang) => (
        <label
          key={lang.code}
          className="fl-btn-secondary justify-start text-left"
        >
          <input
            type="radio"
            name={name}
            checked={value === lang.code}
            aria-label={t(lang.code)}
            onChange={() => onChange(lang.code)}
            onClick={() => {
              if (value === lang.code) onChange(lang.code)
            }}
            className="accent-fl-accent shrink-0"
          />
          <Image
            src={lang.flagPath}
            alt={lang.code}
            width={20}
            height={16}
            className="object-cover"
          />
          {t(lang.code)}
        </label>
      ))}
    </div>
  )
}
