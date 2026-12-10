import {
  act,
  cleanup,
  fireEvent,
  render,
  screen,
  within,
} from '@testing-library/react'
import { NextIntlClientProvider } from 'next-intl'
import { afterEach, expect, it, vi } from 'vitest'
import SettingsPage from '@/app/(app)/settings/page'
import SettingsLayout from '@/app/(app)/settings/layout'
import PreferencesPage from '@/app/(app)/settings/preferences/page'
import StudiesPage from '@/app/(app)/settings/studies/page'
import AccountPage from '@/app/(app)/settings/account/page'
import { useConfigStore } from '@/store/config'
import { useAuthStore } from '@/store/auth'
import { fetchMemories } from '@/lib/memories'
import en from '../../../messages/en.json'
import es from '../../../messages/es.json'
import italian from '../../../messages/it.json'

const navigation = vi.hoisted(() => ({
  pathname: '/settings',
  replace: vi.fn(),
}))
vi.mock('next/navigation', () => ({
  useRouter: () => navigation,
  usePathname: () => navigation.pathname,
}))
vi.mock('@/components/settings/StudyLanguagesSection', () => ({
  StudyLanguagesSection: () => null,
}))
vi.mock('@/components/settings/UsageLimitsSection', () => ({
  UsageLimitsSection: ({ title }: { title: string }) => <p>{title}</p>,
}))
vi.mock('@/lib/memories', async (importOriginal) => ({
  ...(await importOriginal<typeof import('@/lib/memories')>()),
  fetchMemories: vi.fn(),
}))

afterEach(() => {
  cleanup()
  navigation.pathname = '/settings'
  navigation.replace.mockReset()
  vi.mocked(fetchMemories).mockReset()
  window.history.replaceState(null, '', '/')
  useConfigStore.setState(useConfigStore.getInitialState(), true)
  useAuthStore.setState(useAuthStore.getInitialState(), true)
})

it.each([
  { locale: 'es', messages: es, stripeEnabled: false },
  { locale: 'en', messages: en, stripeEnabled: true },
])('sorts settings in $locale', ({ locale, messages, stripeEnabled }) => {
  navigation.pathname = '/settings/preferences'
  useConfigStore.setState({ stripeEnabled, loaded: true })
  render(
    <NextIntlClientProvider locale={locale} messages={messages} timeZone="UTC">
      <SettingsLayout>
        <PreferencesPage />
      </SettingsLayout>
    </NextIntlClientProvider>
  )

  const { settings } = messages
  const titles = [
    settings.accountPrivacy,
    settings.preferences,
    settings.studies,
    ...(stripeEnabled ? [messages.premiumOffer.planSection] : []),
  ].sort(new Intl.Collator(locale).compare)
  const nav = screen.getByRole('navigation', { name: settings.title })
  const links = within(nav).getAllByRole('link')
  expect(links.map((link) => link.textContent)).toEqual(titles)
  expect(within(nav).getByRole('link', { current: 'page' })).toHaveAttribute(
    'href',
    navigation.pathname
  )
  expect(links.map((link) => link.getAttribute('href')).sort()).toEqual([
    '/settings/account',
    ...(stripeEnabled ? ['/settings/plan'] : []),
    '/settings/preferences',
    '/settings/studies',
  ])
  expect(
    screen.queryByRole('button', { name: settings.deleteAccount })
  ).toBeNull()
})

const user = {
  id: 1,
  username: 'learner',
  displayName: 'Learner',
  role: 'user' as const,
  conversation_max_duration: 900,
  conversation_inactivity_timeout: 60,
  target_language: 'en-GB',
}

it('shows only interface language, native language and theme in Preferences', () => {
  navigation.pathname = '/settings/preferences'
  useConfigStore.setState({ loaded: true })
  useAuthStore.getState().setUser(user)
  render(
    <NextIntlClientProvider locale="es" messages={es} timeZone="UTC">
      <SettingsLayout>
        <PreferencesPage />
      </SettingsLayout>
    </NextIntlClientProvider>
  )
  expect(screen.getByRole('heading', { level: 1 })).toHaveTextContent(
    es.settings.preferences
  )
  expect(screen.getByRole('link', { current: 'page' })).toHaveAttribute(
    'href',
    navigation.pathname
  )
  expect(
    screen.getByRole('button', { name: es.settings.themeDark })
  ).toBeVisible()
  expect(screen.getAllByRole('region').map((region) => region.id)).toEqual([
    'account-languages',
    'theme',
  ])
  const languages = screen.getByRole('region', {
    name: es.settings.accountLanguages,
  })
  expect(
    within(languages).getByLabelText(es.settings.uiLocale)
  ).toHaveAttribute('id', 'interface')
  expect(
    within(languages).getByLabelText(es.settings.nativeLanguage)
  ).toHaveAttribute('id', 'native-language')
  expect(within(languages).getByRole('button')).toHaveAccessibleName(
    es.settings.saveChanges
  )
  expect(fetchMemories).not.toHaveBeenCalled()
})

it.each([
  {
    locale: 'es',
    messages: es,
    expected: ['languages', 'conversation', 'usage', 'voice'],
  },
  {
    locale: 'it',
    messages: italian,
    expected: ['voice', 'languages', 'conversation', 'usage'],
  },
])(
  'sorts Studies sections in $locale and hides unsupported voice selection',
  ({ locale, messages, expected }) => {
    navigation.pathname = '/settings/studies'
    useAuthStore.getState().setUser(user)
    useConfigStore.setState({ ttsProvider: 'openai', loaded: true })
    render(
      <NextIntlClientProvider
        locale={locale}
        messages={messages}
        timeZone="UTC"
      >
        <SettingsLayout>
          <StudiesPage />
        </SettingsLayout>
      </NextIntlClientProvider>
    )
    expect(screen.getByRole('link', { current: 'page' })).toHaveTextContent(
      messages.settings.studies
    )
    expect(screen.getAllByRole('region').map((region) => region.id)).toEqual(
      expected
    )
    act(() => useConfigStore.setState({ ttsProvider: 'local' }))
    expect(
      screen.queryByRole('region', { name: messages.settings.cardTutorVoice })
    ).toBeNull()
    expect(fetchMemories).not.toHaveBeenCalled()
  }
)

it('keeps the memory draft in Account across study languages and clears it on a new session', async () => {
  useAuthStore.getState().setUser(user)
  vi.mocked(fetchMemories).mockResolvedValue({ memories: [] })
  render(
    <NextIntlClientProvider locale="es" messages={es} timeZone="UTC">
      <AccountPage />
    </NextIntlClientProvider>
  )
  const input = await screen.findByLabelText(es.settings.memoryInputLabel)
  await screen.findByText(es.settings.memoryEmpty)
  fireEvent.change(input, { target: { value: 'Un recuerdo sin guardar' } })
  act(() =>
    useAuthStore.getState().setUser({ ...user, target_language: 'en-US' })
  )
  expect(input).toHaveValue('Un recuerdo sin guardar')
  expect(fetchMemories).toHaveBeenCalledTimes(1)

  act(() => {
    useAuthStore.getState().startSession('new-session')
    useAuthStore.getState().setUser({ ...user, id: 2 })
  })
  await screen.findByText(es.settings.memoryEmpty)
  expect(screen.getByLabelText(es.settings.memoryInputLabel)).toHaveValue('')
  expect(fetchMemories).toHaveBeenCalledTimes(2)
})

it('ignores a memory list from a previous account when its response arrives late', async () => {
  const first =
    Promise.withResolvers<Awaited<ReturnType<typeof fetchMemories>>>()
  vi.mocked(fetchMemories)
    .mockReturnValueOnce(first.promise)
    .mockResolvedValueOnce({ memories: [] })
  useAuthStore.getState().setUser(user)
  render(
    <NextIntlClientProvider locale="es" messages={es} timeZone="UTC">
      <AccountPage />
    </NextIntlClientProvider>
  )
  act(() => {
    useAuthStore.getState().startSession('new-session')
    useAuthStore.getState().setUser({ ...user, id: 2 })
  })
  await screen.findByText(es.settings.memoryEmpty)
  await act(async () =>
    first.resolve({
      memories: [
        {
          id: 1,
          content: 'Solo de la primera cuenta',
          source: 'manual',
          created_at: '2026-12-01T12:00:00Z',
        },
      ],
    })
  )
  expect(screen.queryByText('Solo de la primera cuenta')).toBeNull()
  expect(screen.getByText(es.settings.memoryEmpty)).toBeVisible()
})

it.each([
  ['/settings', '/settings/account'],
  ['/settings?plan=yearly#plan', '/settings/plan?plan=yearly'],
  ['/settings#legal', '/settings/account#privacy'],
  ['/settings#preferences', '/settings/preferences#theme'],
  ['/settings#voice', '/settings/studies#conversation'],
  ['/settings#community', '/help/review'],
  ['/settings#account', '/settings/account'],
  ['/settings/preferences#languages', '/settings/studies#languages'],
  ['/settings/preferences#lingu', '/settings/studies#conversation'],
  [
    '/settings/preferences?from=link#memories',
    '/settings/account?from=link#memories',
  ],
])('redirects old bookmark %s', (url, destination) => {
  window.history.replaceState(null, '', url)
  render(
    <NextIntlClientProvider locale="en" messages={en} timeZone="UTC">
      {url.startsWith('/settings/preferences') ? (
        <PreferencesPage />
      ) : (
        <SettingsPage />
      )}
    </NextIntlClientProvider>
  )
  expect(navigation.replace).toHaveBeenCalledWith(destination)
})
