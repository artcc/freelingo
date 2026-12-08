import { render } from '@testing-library/react'
import { NextIntlClientProvider } from 'next-intl'
import { describe, expect, it, vi } from 'vitest'
import { ExerciseTypeLabel } from '@/components/comprehension/ExerciseTypeLabel'
import { SUPPORTED_LOCALES } from '@/lib/locales'

const readingTypes = [
  'notice',
  'email',
  'article',
  'news',
  'blog_post',
  'review',
  'essay',
]
const listeningTypes = [
  'monologue',
  'announcement',
  'voicemail',
  'dialogue',
  'story',
  'podcast',
  'interview',
  'news',
  'conversation',
  'news_report',
  'lecture',
  'debate',
]
const types = [...new Set([...readingTypes, ...listeningTypes])]

describe('comprehension exercise type labels', () => {
  it.each(SUPPORTED_LOCALES)(
    'renders current and historical formats in %s',
    async (locale) => {
      const messages = (await import(`../../../messages/${locale}.json`))
        .default
      const labels = messages.comprehensionExerciseTypes
      const onError = vi.fn()
      const { getAllByRole } = render(
        <NextIntlClientProvider
          locale={locale}
          messages={messages}
          timeZone="UTC"
          onError={onError}
        >
          <ul>
            {types.map((type) => (
              <li key={type}>
                <ExerciseTypeLabel type={type} />
              </li>
            ))}
          </ul>
        </NextIntlClientProvider>
      )
      expect(Object.keys(labels).sort()).toEqual([...types].sort())
      getAllByRole('listitem').forEach((item, index) => {
        const label = labels[types[index]]
        expect(label.trim()).not.toBe('')
        expect(item.textContent).toBe(label)
      })
      expect(onError).not.toHaveBeenCalled()
    }
  )
})
