import { cleanup, render, screen } from '@testing-library/react'
import { NextIntlClientProvider } from 'next-intl'
import { afterEach, expect, it } from 'vitest'
import { SummarySection } from '@/components/settings/SummarySection'
import messages from '../../../messages/es.json'

afterEach(cleanup)

it('links the two overview shortcuts to study languages and account memories', () => {
  render(
    <NextIntlClientProvider locale="es" messages={messages} timeZone="UTC">
      <SummarySection />
    </NextIntlClientProvider>
  )

  expect(screen.getAllByRole('link')).toHaveLength(2)
  expect(screen.getByRole('link', { name: /Mis idiomas/ })).toHaveAttribute(
    'href',
    '/settings/studies#languages'
  )
  expect(
    screen.getByRole('link', { name: /Gestionar memorias/ })
  ).toHaveAttribute('href', '/settings/account#memories')
})
