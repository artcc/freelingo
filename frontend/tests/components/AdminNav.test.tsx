import { render, screen } from '@testing-library/react'
import { NextIntlClientProvider } from 'next-intl'
import { expect, it, vi } from 'vitest'
import { AdminNav } from '@/components/admin/AdminNav'
import de from '../../../messages/de.json'
import es from '../../../messages/es.json'

vi.mock('next/navigation', () => ({ usePathname: () => '/admin' }))

it('keeps overview first and reorders the sections when the interface language changes', () => {
  const nav = (locale: string, messages: typeof es.admin | typeof de.admin) => (
    <NextIntlClientProvider locale={locale} messages={{ admin: messages }}>
      <AdminNav />
    </NextIntlClientProvider>
  )
  const labels = () => screen.getAllByRole('link').map((link) => link.textContent)
  const view = render(nav('es', es.admin))
  expect(labels()).toEqual([
    'Resumen', 'Analíticas', 'Feedback', 'Marketing', 'Reseñas', 'Sistema', 'Usuarios',
  ])
  view.rerender(nav('de', de.admin))
  expect(labels()).toEqual([
    'Übersicht', 'Benutzer', 'Bewertungen', 'Feedback', 'Marketing', 'Nutzungsanalyse', 'System',
  ])
})
