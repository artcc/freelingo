import { render, screen } from '@testing-library/react'
import { NextIntlClientProvider } from 'next-intl'
import { expect, it, vi } from 'vitest'
import { redirect } from 'next/navigation'
import AdminPage from '@/app/(app)/admin/page'
import { AdminNav } from '@/components/admin/AdminNav'
import de from '../../../messages/de.json'
import es from '../../../messages/es.json'

vi.mock('next/navigation', () => ({
  usePathname: () => '/admin/users/42',
  redirect: vi.fn(),
}))

it('opens Users on direct entry to Admin', () => {
  AdminPage()
  expect(redirect).toHaveBeenCalledWith('/admin/users')
})

it('reorders the sections when the interface language changes', () => {
  const nav = (locale: string, messages: typeof es.admin | typeof de.admin) => (
    <NextIntlClientProvider locale={locale} messages={{ admin: messages }}>
      <AdminNav />
    </NextIntlClientProvider>
  )
  const labels = () => screen.getAllByRole('link').map((link) => link.textContent)
  const view = render(nav('es', es.admin))
  expect(labels()).toEqual([
    'Analíticas', 'Feedback', 'Marketing', 'Reseñas', 'Sistema', 'Usuarios',
  ])
  expect(screen.getByRole('link', { current: 'page' })).toHaveAttribute(
    'href',
    '/admin/users'
  )
  view.rerender(nav('de', de.admin))
  expect(labels()).toEqual([
    'Benutzer', 'Bewertungen', 'Feedback', 'Marketing', 'Nutzungsanalyse', 'System',
  ])
})
