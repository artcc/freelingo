import {
  act,
  cleanup,
  fireEvent,
  render,
  screen,
  waitFor,
  within,
} from '@testing-library/react'
import { NextIntlClientProvider } from 'next-intl'
import { afterEach, beforeEach, expect, it, vi } from 'vitest'
import AccountPage from '@/app/(app)/settings/account/page'
import { useAuthStore, type User } from '@/store/auth'
import en from '../../../messages/en.json'
import es from '../../../messages/es.json'

vi.mock('@/components/settings/ProfileSection', () => ({
  ProfileSection: () => null,
}))
vi.mock('@/components/settings/MemoriesSection', () => ({
  MemoriesSection: () => null,
}))

const user: User = {
  id: 1,
  username: 'learner',
  displayName: 'Learner',
  role: 'user',
  target_language: 'en-GB',
  conversation_max_duration: 900,
  conversation_inactivity_timeout: 60,
}
const copy = en.settings.dataExport
const filename = 'freelingo-export-20261230T143000Z.zip'
// Small ZIP containing one empty file named "a".
const zip = Uint8Array.from(
  (
    '504b0304140000000000000021000000000000000000000000000100000061' +
    '504b010214001400000000000000210000000000000000000000000001000000000000000000000000000000000061' +
    '504b050600000000010001002f0000001f0000000000'
  ).match(/../g)!,
  (byte) => parseInt(byte, 16)
)
const download = vi.fn()

function archive(body = zip, status = 200) {
  return new Response(body, {
    status,
    headers: {
      'Content-Length': String(zip.length),
      'Content-Type': 'application/zip',
      'Content-Disposition': `attachment; filename="${filename}"`,
      'Cache-Control': 'private, no-store',
    },
  })
}

beforeEach(() => {
  useAuthStore.getState().startSession('original')
  useAuthStore.getState().setUser(user)
  vi.stubGlobal('fetch', vi.fn())
  vi.spyOn(URL, 'createObjectURL').mockReturnValue('blob:archive')
  vi.spyOn(URL, 'revokeObjectURL').mockImplementation(() => {})
  download.mockReset()
  vi.spyOn(HTMLAnchorElement.prototype, 'click').mockImplementation(function (
    this: HTMLAnchorElement
  ) {
    download(this.href, this.download)
  })
})

afterEach(() => {
  cleanup()
  vi.useRealTimers()
  vi.unstubAllGlobals()
})

function renderAccount(locale = 'en') {
  return render(
    <NextIntlClientProvider
      locale={locale}
      messages={locale === 'es' ? es : en}
      timeZone="UTC"
    >
      <AccountPage />
    </NextIntlClientProvider>
  )
}

function open(labels = copy) {
  const opener = screen.getByRole('button', { name: labels.title })
  opener.focus()
  fireEvent.click(opener)
  const dialog = screen.getByRole('dialog', { name: labels.title })
  const input = within(dialog).getByLabelText<HTMLInputElement>(labels.password)
  const submit = within(dialog).getByRole('button', { name: labels.download })
  return { opener, dialog, input, submit }
}

function send({ input, submit }: ReturnType<typeof open>, value = 'a') {
  fireEvent.change(input, { target: { value } })
  fireEvent.click(submit)
}

it.each(['user', 'admin'] as const)(
  'groups export, logout and any deletion action in session and security for %s',
  (role) => {
    useAuthStore.getState().setUser({ ...user, role })
    renderAccount()
    const card = within(
      screen.getByRole('region', { name: en.settings.cardSessionSecurity })
    )
    const buttons = card.getAllByRole('button')
    const opener = card.getByRole('button', { name: copy.title })
    expect(opener).toHaveClass('fl-btn-secondary')
    expect(buttons.map((button) => button.textContent)).toEqual([
      copy.title,
      en.common.logout,
      ...(role === 'admin' ? [] : [en.settings.deleteAccount]),
    ])
    expect(card.getAllByRole('separator')).toHaveLength(buttons.length - 1)
    expect(card.getByText(copy.description)).toBeVisible()
    expect(card.getByText(copy.warning)).toBeVisible()
    expect(fetch).not.toHaveBeenCalled()
  }
)

it('focuses and clears the password on keyboard dismissal, returning focus', async () => {
  renderAccount()
  const { opener, dialog, input } = open()
  expect(dialog).toHaveAccessibleDescription(copy.warning)
  expect(input).toHaveAttribute('autocomplete', 'current-password')
  expect(input).toHaveAttribute('type', 'password')
  expect(input).toBeRequired()
  await waitFor(() => expect(input).toHaveFocus())
  fireEvent.change(input, { target: { value: 'draft' } })
  fireEvent.keyDown(input, { key: 'Escape' })
  expect(input).toHaveValue('')
  await waitFor(() => expect(opener).toHaveFocus())
  expect(open().input).toHaveValue('')
  expect(fetch).not.toHaveBeenCalled()
})

it('sends only the exact password and downloads the entire ZIP once after a language switch and token rotation', async () => {
  const body = Promise.withResolvers<Blob>()
  const response = archive()
  const blob = vi.spyOn(response, 'blob').mockReturnValue(body.promise)
  vi.mocked(fetch).mockResolvedValueOnce(response)
  renderAccount()
  const form = open()
  const password = ` ${'🌍'.repeat(23)} `
  send(form, password)
  expect(form.input).toHaveValue('')
  expect(form.submit).toBeDisabled()
  expect(form.submit).toHaveAttribute('aria-busy', 'true')
  expect(within(form.dialog).getByRole('status')).toHaveTextContent(
    copy.preparing
  )
  fireEvent.submit(form.input.form!)
  await waitFor(() => expect(blob).toHaveBeenCalledOnce())
  expect(fetch).toHaveBeenCalledExactlyOnceWith(
    '/api/auth/me/export',
    expect.objectContaining({
      method: 'POST',
      headers: {
        Authorization: 'Bearer original',
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ current_password: password }),
      cache: 'no-store',
      redirect: 'error',
    })
  )
  expect(URL.createObjectURL).not.toHaveBeenCalled()
  act(() => {
    useAuthStore.getState().setTokens('rotated')
    useAuthStore.getState().setUser({ ...user, target_language: 'fr-FR' })
  })
  const complete = await archive().blob()
  await act(async () => body.resolve(complete))
  await waitFor(() =>
    expect(URL.revokeObjectURL).toHaveBeenCalledExactlyOnceWith('blob:archive')
  )
  expect(URL.createObjectURL).toHaveBeenCalledOnce()
  expect(vi.mocked(URL.createObjectURL).mock.calls[0][0]).toBe(complete)
  expect(download).toHaveBeenCalledExactlyOnceWith('blob:archive', filename)
  expect(screen.queryByRole('dialog')).toBeNull()
  expect(document.querySelector('a[download]')).toBeNull()
})

it('rejects oversized passwords locally and uses normal session recovery on 401', async () => {
  vi.mocked(fetch)
    .mockResolvedValueOnce(new Response(null, { status: 401 }))
    .mockResolvedValueOnce(Response.json({ access_token: 'renewed' }))
    .mockResolvedValueOnce(archive())
  renderAccount()
  const form = open()
  send(form, 'a'.repeat(26))
  expect(form.input).toHaveValue('')
  expect(form.input).toHaveAttribute('aria-invalid', 'true')
  expect(fetch).not.toHaveBeenCalled()
  send(form)
  await waitFor(() => expect(download).toHaveBeenCalledOnce())
  expect(vi.mocked(fetch).mock.calls.map(([url]) => url)).toEqual([
    '/api/auth/me/export',
    '/api/auth/refresh',
    '/api/auth/me/export',
  ])
  expect(vi.mocked(fetch).mock.lastCall?.[1]?.headers).toMatchObject({
    Authorization: 'Bearer renewed',
  })
})

it.each([
  [403, 'invalid_current_password', 'invalidPassword'],
  [409, 'export_in_progress', 'inProgress'],
  [422, 'invalid_export_request', 'failed'],
  [429, 'rate_limit_exceeded', 'rateLimited'],
  [503, 'export_unavailable', 'failed'],
  [403, 'private server detail', 'failed'],
] as const)(
  'localizes %i (%s) and allows a fresh manual attempt without logging out',
  async (status, detail, key) => {
    vi.mocked(fetch)
      .mockResolvedValueOnce(Response.json({ detail }, { status }))
      .mockResolvedValueOnce(archive())
    renderAccount('es')
    const labels = es.settings.dataExport
    const form = open(labels)
    send(form)
    const error = await within(form.dialog).findByRole('alert')
    expect(error.textContent).toBe(labels[key])
    expect(form.input).toHaveValue('')
    expect(form.input).toHaveAccessibleDescription(labels[key])
    expect(useAuthStore.getState().accessToken).toBe('original')
    expect(fetch).toHaveBeenCalledTimes(1)
    expect(URL.createObjectURL).not.toHaveBeenCalled()
    send(form, 'second')
    await waitFor(() => expect(download).toHaveBeenCalledOnce())
    expect(fetch).toHaveBeenCalledTimes(2)
    expect(vi.mocked(fetch).mock.lastCall?.[1]?.body).toBe(
      JSON.stringify({ current_password: 'second' })
    )
  }
)

it('honors Retry-After across dismissal without sending an automatic retry', async () => {
  vi.useFakeTimers()
  vi.mocked(fetch).mockResolvedValueOnce(
    new Response(null, { status: 429, headers: { 'Retry-After': '5' } })
  )
  renderAccount()
  const form = open()
  await act(async () => send(form))
  expect(form.submit).toBeDisabled()
  fireEvent.click(
    within(form.dialog).getByRole('button', { name: en.common.cancel })
  )
  const reopened = open()
  expect(within(reopened.dialog).getByRole('alert')).toHaveTextContent(
    copy.rateLimited
  )
  act(() => vi.advanceTimersByTime(4999))
  expect(reopened.submit).toBeDisabled()
  act(() => vi.advanceTimersByTime(1))
  expect(reopened.submit).toBeEnabled()
  expect(fetch).toHaveBeenCalledOnce()
})

it.each([
  'offline',
  'interrupted body',
  'partial response',
  'missing length',
  'short body',
  'truncated ZIP',
  'error body',
  'wrong MIME type',
  'unsafe name',
])('rejects the download on %s and permits retry', async (failure) => {
  const response = archive(
    failure === 'short body' ? zip.slice(0, -1) : zip,
    failure === 'partial response' ? 206 : 200
  )
  if (failure === 'missing length') response.headers.delete('Content-Length')
  if (failure === 'wrong MIME type')
    response.headers.set('Content-Type', 'application/json')
  if (failure === 'unsafe name')
    response.headers.set(
      'Content-Disposition',
      'attachment; filename="../x.zip"'
    )
  if (failure === 'interrupted body')
    vi.spyOn(response, 'blob').mockRejectedValue(new Error('disconnected'))
  if (failure === 'truncated ZIP' || failure === 'error body') {
    const blob = new Blob([
      failure === 'truncated ZIP' ? zip.slice(0, -8) : '{}',
    ])
    response.headers.set('Content-Length', String(blob.size))
    vi.spyOn(response, 'blob').mockResolvedValue(blob)
  }
  if (failure === 'offline') vi.mocked(fetch).mockRejectedValueOnce(new Error())
  else vi.mocked(fetch).mockResolvedValueOnce(response)
  renderAccount()
  const form = open()
  send(form)
  expect(await within(form.dialog).findByRole('alert')).toHaveTextContent(
    copy.failed
  )
  expect(URL.createObjectURL).not.toHaveBeenCalled()
  expect(form.submit).toBeEnabled()
  expect(form.input).toHaveValue('')
  vi.mocked(fetch).mockResolvedValueOnce(archive())
  send(form)
  await waitFor(() => expect(download).toHaveBeenCalledOnce())
})

it.each([
  ['request', 'cancel'],
  ['body', 'escape'],
  ['request', 'session'],
  ['body', 'session'],
  ['request', 'logout'],
  ['body', 'account'],
  ['body', 'unmount'],
] as const)(
  'aborts during %s on %s and discards late results',
  async (phase, change) => {
    const pending = Promise.withResolvers<Response>()
    const body = Promise.withResolvers<Blob>()
    const response = archive()
    const blob = vi.spyOn(response, 'blob').mockReturnValue(body.promise)
    vi.mocked(fetch).mockReturnValueOnce(pending.promise)
    const view = renderAccount()
    const form = open()
    send(form)
    if (phase === 'body') {
      await act(async () => pending.resolve(response))
      expect(blob).toHaveBeenCalledOnce()
    }
    const signal = vi.mocked(fetch).mock.calls[0][1]?.signal
    act(() => {
      if (change === 'cancel')
        fireEvent.click(
          within(form.dialog).getByRole('button', { name: en.common.cancel })
        )
      if (change === 'escape') fireEvent.keyDown(form.dialog, { key: 'Escape' })
      if (change === 'session') {
        useAuthStore.getState().startSession('replacement')
        useAuthStore.getState().setUser(user)
      }
      if (change === 'logout') useAuthStore.getState().logout()
      if (change === 'account')
        useAuthStore.getState().setUser({ ...user, id: 2 })
      if (change === 'unmount') view.unmount()
    })
    expect(signal?.aborted).toBe(true)
    expect(screen.queryByRole('dialog')).toBeNull()
    await act(async () => {
      pending.resolve(response)
      body.resolve(await archive().blob())
    })
    expect(URL.createObjectURL).not.toHaveBeenCalled()
    expect(download).not.toHaveBeenCalled()
  }
)

it('discards a delayed password error while another session is preparing a ZIP', async () => {
  const body = Promise.withResolvers<{ detail: string }>()
  const response = new Response(null, { status: 403 })
  const json = vi.spyOn(response, 'json').mockReturnValue(body.promise)
  const next = Promise.withResolvers<Response>()
  vi.mocked(fetch)
    .mockResolvedValueOnce(response)
    .mockReturnValueOnce(next.promise)
  renderAccount()
  send(open())
  await waitFor(() => expect(json).toHaveBeenCalledOnce())
  act(() => useAuthStore.getState().setUser({ ...user, id: 2 }))
  const form = open()
  send(form)
  await act(async () => body.resolve({ detail: 'invalid_current_password' }))
  expect(form.submit).toBeDisabled()
  expect(screen.queryByRole('alert')).toBeNull()
  await act(async () => next.resolve(archive()))
  await waitFor(() => expect(download).toHaveBeenCalledOnce())
})
