import { afterEach, expect, it, vi } from 'vitest'
import {
  cleanup,
  fireEvent,
  render,
  screen,
  within,
} from '@testing-library/react'
import { LandingNav } from '@/components/ui/landing-nav'

vi.mock('next-intl', () => ({
  useTranslations: () => (key: string) => key,
}))

afterEach(() => {
  cleanup()
  vi.unstubAllGlobals()
})

function renderNavigation() {
  render(
    <>
      <LandingNav
        hasSession={false}
        stripeEnabled={false}
        showReviews
        navFeatures="Features"
        navApps="Apps"
        navReviews="Reviews"
        navPricing="Prices"
        navFAQ="FAQ"
        signIn="Sign in"
        dashboard="Dashboard"
      />
      <section id="features" />
      <section id="apps" />
      <section id="reviews" />
      <section id="modalities" />
      <section id="faq" />
    </>
  )
}

it('marks the section at the reading position in both menus and clears it outside linked sections', () => {
  let appsTop = 80
  vi.spyOn(HTMLElement.prototype, 'getBoundingClientRect').mockImplementation(
    function (this: HTMLElement) {
      if (this.id === 'apps') return new DOMRect(0, appsTop, 800, 600)
      if (this.id === 'reviews') return new DOMRect(0, appsTop + 600, 800, 400)
      return new DOMRect()
    }
  )
  renderNavigation()
  const nav = screen.getByRole('navigation')
  const current = () => nav.querySelectorAll('a[aria-current="location"]')
  expect(current()).toHaveLength(1)
  expect(current()[0]).toHaveTextContent('Apps')

  const toggle = screen.getByRole('button', { name: 'openMenu' })
  fireEvent.click(toggle)
  const mobile = document.getElementById(toggle.getAttribute('aria-controls')!)!
  expect(within(mobile).getByRole('link', { name: 'Apps' })).toHaveAttribute(
    'aria-current',
    'location'
  )
  fireEvent.click(toggle)

  appsTop = -500
  fireEvent.scroll(window)
  expect(current()).toHaveLength(1)
  expect(current()[0]).toHaveTextContent('Reviews')
  appsTop = -1100
  fireEvent.scroll(window)
  expect(current()).toHaveLength(0)
  appsTop = 900
  fireEvent.resize(window)
  expect(current()).toHaveLength(0)
})

it('marks FAQ at the end of the page even if it cannot scroll to the top', () => {
  vi.stubGlobal('scrollY', 1200)
  vi.spyOn(document.documentElement, 'scrollHeight', 'get').mockReturnValue(
    window.innerHeight + 1200
  )
  renderNavigation()
  expect(screen.getByRole('link', { name: 'FAQ' })).toHaveAttribute(
    'aria-current',
    'location'
  )
  expect(screen.queryByRole('link', { name: 'Prices' })).toBeNull()
})
