import { act, cleanup, fireEvent, render, screen, waitFor, within } from '@testing-library/react'
import { createTranslator, NextIntlClientProvider } from 'next-intl'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

import AdminMarketingPage from '@/app/(app)/admin/marketing/page'
import { apiFetch } from '@/lib/api'
import { NATIVE_LANGUAGES } from '@/lib/locales'
import { useAuthStore, type User } from '@/store/auth'
import en from '../../../messages/en.json'

vi.mock('@/lib/api', () => ({ apiFetch: vi.fn() }))
vi.mock('@/components/admin/AdminNav', () => ({ AdminNav: () => null }))

const fetchMarketing = vi.mocked(apiFetch)
const panel = en.admin.marketingPanel
const formatPanel = createTranslator({
  locale: 'en',
  messages: en,
  namespace: 'admin.marketingPanel',
})
const prefix = '/api/admin/marketing'
const admin: User = {
  id: 8,
  username: 'admin',
  displayName: 'Admin',
  role: 'admin',
  native_language: 'es',
  conversation_max_duration: 0,
  conversation_inactivity_timeout: 0,
}
const translations = Object.fromEntries(NATIVE_LANGUAGES.map((code) => [
  code, { subject: `Subject ${code}`, body: `Body ${code}` },
]))
const campaign = {
  id: '0632e69b-4007-4a47-be79-fa6d7f0f26c7',
  running: false,
  stopped: false,
  lots: {
    en: { status: 'pending', total: 3, accepted: 0, failed: 0 },
    es: { status: 'pending', total: 2, accepted: 0, failed: 0 },
  },
}
const campaignPath = `${prefix}/campaigns/${campaign.id}`

beforeEach(() => {
  fetchMarketing.mockReset()
  sessionStorage.clear()
  useAuthStore.setState({ user: admin, sessionVersion: 1 })
})

afterEach(() => {
  cleanup()
  vi.useRealTimers()
  useAuthStore.setState(useAuthStore.getInitialState())
})

function show() {
  return render(
    <NextIntlClientProvider locale="en" messages={en} timeZone="UTC">
      <AdminMarketingPage />
    </NextIntlClientProvider>
  )
}

function audience(enabled = true) {
  return Response.json({ opted_in: 5, total: 9, email_enabled: enabled })
}

function button(name: string) {
  return screen.getByRole('button', { name })
}

async function closeDelivery() {
  fireEvent.click(button(panel.close))
  await waitFor(() =>
    expect(screen.queryByRole('dialog')).not.toBeInTheDocument()
  )
}

function input(label: string, value: string) {
  fireEvent.change(screen.getByLabelText(label), { target: { value } })
}

async function writeDraft() {
  await screen.findByText(/5 \/ 9/)
  expect(screen.getByLabelText(panel.source)).toHaveValue('es')
  input(panel.subject, translations.es.subject)
  input(panel.body, translations.es.body)
  fireEvent.click(button(panel.translate))
}

function callsTo(path: string) {
  return fetchMarketing.mock.calls.filter(([url]) => url === path)
}

describe('admin marketing', () => {
  it('limits Unicode code points without splitting pairs or invalidating translations on a truncated no-op', async () => {
    const source = { subject: '🐱'.repeat(160), body: '🐱'.repeat(5000) }
    fetchMarketing
      .mockResolvedValueOnce(audience())
      .mockResolvedValueOnce(Response.json({ translations: { ...translations, es: source } }))
    show()
    await screen.findByText(/5 \/ 9/)
    input(panel.subject, '🐱'.repeat(161))
    input(panel.body, '🐱'.repeat(5001))
    expect(screen.getByLabelText(panel.subject)).toHaveValue(source.subject)
    expect(screen.getByLabelText(panel.body)).toHaveValue(source.body)
    fireEvent.click(button(panel.translate))
    await screen.findByLabelText(panel.translations)
    input(panel.translations, 'cs')
    for (const field of ['subject', 'body'] as const) {
      fireEvent.change(screen.getByDisplayValue(source[field]), {
        target: { value: `${source[field]}x` },
      })
      expect(screen.getByDisplayValue('Subject cs')).toBeVisible()
      expect(button(panel.openSend)).toBeEnabled()
    }
  })

  it('requires twenty current translations, previews the edited locale in a sandbox and invalidates changes to the source', async () => {
    const incomplete = { ...translations }
    delete incomplete.cs
    fetchMarketing
      .mockResolvedValueOnce(audience())
      .mockResolvedValueOnce(Response.json({ translations: incomplete }))
      .mockResolvedValueOnce(Response.json({ translations }))
      .mockResolvedValueOnce(Response.json({ subject: 'Reviewed', html: '<p>Reviewed body</p>' }))
    show()
    await writeDraft()
    expect(await screen.findByRole('alert')).toBeVisible()
    expect(button(panel.openSend)).toBeDisabled()
    fireEvent.click(button(panel.translate))
    const selector = await screen.findByLabelText(panel.translations)
    fireEvent.change(selector, { target: { value: 'cs' } })
    fireEvent.change(screen.getByDisplayValue('Subject cs'), { target: { value: 'Reviewed' } })
    fireEvent.click(button(panel.preview))
    const frame = await screen.findByTitle(panel.preview)
    expect(frame).toHaveAttribute('sandbox', '')
    expect(frame).toHaveAttribute('srcdoc', '<p>Reviewed body</p>')
    expect(JSON.parse(String(callsTo(`${prefix}/preview`)[0][1]?.body))).toEqual({
      locale: 'cs', subject: 'Reviewed', body: 'Body cs',
    })
    expect(button(panel.openSend)).toBeEnabled()
    fireEvent.change(screen.getAllByLabelText(panel.subject)[0], { target: { value: 'New original' } })
    expect(screen.queryByTitle(panel.preview)).not.toBeInTheDocument()
    expect(screen.queryByLabelText(panel.translations)).not.toBeInTheDocument()
    expect(button(panel.openSend)).toBeDisabled()
    expect(callsTo(`${prefix}/campaigns`)).toHaveLength(0)
  })

  it('keeps sending disabled when the backend reports email is disabled', async () => {
    fetchMarketing
      .mockResolvedValueOnce(audience(false))
      .mockResolvedValueOnce(Response.json({ translations }))
    show()
    await writeDraft()
    await screen.findByLabelText(panel.translations)
    expect(screen.getByText(panel.disabled)).toBeVisible()
    expect(button(panel.openSend)).toBeDisabled()
  })

  it('freezes once, sends only confirmed lots, and keeps completed lots disabled across reopen and reload', async () => {
    const finishing = Promise.withResolvers<Response>()
    const complete = {
      ...campaign,
      lots: {
        ...campaign.lots,
        es: { status: 'sent', total: 2, accepted: 1, failed: 1 },
      },
    }
    let current = campaign
    fetchMarketing.mockImplementation(async (url) => {
      switch (url) {
        case `${prefix}/audience`:
          return audience()
        case `${prefix}/translate`:
          return Response.json({ translations })
        case `${prefix}/campaigns`:
          return Response.json(campaign)
        case campaignPath:
          return Response.json(current)
        case `${campaignPath}/send`:
          return finishing.promise
        default:
          throw new Error('Unexpected request')
      }
    })
    const page = show()
    await writeDraft()
    await screen.findByLabelText(panel.translations)
    input(panel.translations, 'en')
    fireEvent.change(screen.getByDisplayValue('Subject en'), {
      target: { value: 'Edited' },
    })
    fireEvent.click(button(panel.openSend))
    let dialog = await screen.findByRole('dialog', { name: panel.modalTitle })
    expect(callsTo(`${campaignPath}/send`)).toHaveLength(0)
    expect(
      JSON.parse(String(callsTo(`${prefix}/campaigns`)[0][1]?.body))
    ).toEqual({
      source_locale: 'es',
      translations: {
        ...translations,
        en: { ...translations.en, subject: 'Edited' },
      },
    })
    const all = within(dialog).getByLabelText(panel.selectAll)
    fireEvent.click(all)
    expect(button(formatPanel('confirmSend', { count: 5 }))).toBeEnabled()
    fireEvent.click(within(dialog).getByLabelText(en.languages.en))
    const send = button(formatPanel('confirmSend', { count: 2 }))
    fireEvent.click(send)
    fireEvent.click(send)
    expect(send).toBeDisabled()
    expect(send).toHaveAttribute('aria-busy', 'true')
    expect(callsTo(`${campaignPath}/send`)).toHaveLength(1)
    expect(
      JSON.parse(String(callsTo(`${campaignPath}/send`)[0][1]?.body))
    ).toEqual({ locales: ['es'] })
    expect(all).toBeDisabled()
    expect(button(panel.close)).toBeDisabled()
    fireEvent.keyDown(dialog, { key: 'Escape' })
    expect(dialog).toBeVisible()
    current = { ...campaign, running: true }
    await act(async () => finishing.resolve(Response.json(current)))
    expect(all).toBeDisabled()
    expect(button(panel.close)).toBeEnabled()
    fireEvent.keyDown(dialog, { key: 'Escape' })
    await waitFor(() => expect(dialog).not.toBeInTheDocument())
    const reopen = button(panel.openSend)
    await waitFor(() => expect(reopen).toHaveFocus())
    current = complete
    fireEvent.click(reopen)
    dialog = await screen.findByRole('dialog', { name: panel.modalTitle })
    expect(callsTo(`${campaignPath}/send`)).toHaveLength(1)
    expect(
      await within(dialog).findByText(
        formatPanel('progress', { accepted: 1, failed: 1, total: 2 })
      )
    ).toBeVisible()
    expect(within(dialog).getByLabelText(en.languages.es)).toBeDisabled()
    await closeDelivery()
    expect(screen.getByDisplayValue('Edited')).toHaveAttribute('readonly')
    expect(
      screen.queryByRole('button', { name: panel.backToDraft })
    ).not.toBeInTheDocument()
    fireEvent.click(button(panel.openSend))
    dialog = await screen.findByRole('dialog')
    await waitFor(() =>
      expect(within(dialog).getByLabelText(en.languages.en)).toBeEnabled()
    )
    expect(within(dialog).getByLabelText(en.languages.es)).toBeDisabled()
    expect(sessionStorage.length).toBe(1)
    expect(sessionStorage.getItem(sessionStorage.key(0)!)).toBe(campaign.id)
    page.unmount()
    show()
    fireEvent.click(await screen.findByRole('button', { name: panel.openSend }))
    dialog = await screen.findByRole('dialog')
    await waitFor(() =>
      expect(within(dialog).getByLabelText(en.languages.en)).toBeEnabled()
    )
    expect(within(dialog).getByLabelText(en.languages.es)).toBeDisabled()
    expect(callsTo(`${prefix}/campaigns`)).toHaveLength(1)
    await closeDelivery()
    fireEvent.click(button(panel.newCampaign))
    expect(screen.getByLabelText(panel.body)).toHaveValue('')
    expect(sessionStorage.length).toBe(0)
  })

  it.each(['conflict', 'lost response', 'gateway timeout', 'client timeout'])(
    'reconciles a %s on the same campaign without replaying the send',
    async (failure) => {
      const running = { ...campaign, running: true }
      let status = campaign
      const deadline = new AbortController()
      sessionStorage.setItem(`admin-marketing:${admin.id}`, campaign.id)
      fetchMarketing.mockImplementation(async (url, options) => {
        if (url === `${prefix}/audience`) return audience()
        if (url === campaignPath) {
          options?.signal?.throwIfAborted()
          return Response.json(status)
        }
        if (url === `${campaignPath}/send`) {
          status = running
          if (failure === 'conflict') return new Response(null, { status: 409 })
          if (failure === 'gateway timeout')
            return new Response(null, { status: 504 })
          if (failure === 'client timeout') {
            const signal = options?.signal
            if (!signal) throw new Error('Missing send signal')
            return new Promise<Response>((_, reject) => {
              signal.addEventListener('abort', () => reject(signal.reason), {
                once: true,
              })
            })
          }
          throw new TypeError('Network error')
        }
        throw new Error('Unexpected request')
      })
      show()
      const reopen = await screen.findByRole('button', { name: panel.openSend })
      const newCampaign = button(panel.newCampaign)
      fireEvent.click(reopen)
      const checkbox = await screen.findByLabelText(en.languages.en)
      await waitFor(() => expect(checkbox).toBeEnabled())
      fireEvent.click(checkbox)
      vi.useFakeTimers()
      const timeout = vi
        .spyOn(AbortSignal, 'timeout')
        .mockReturnValueOnce(deadline.signal)
      await act(async () => {
        fireEvent.click(button(formatPanel('confirmSend', { count: 3 })))
      })
      if (failure === 'client timeout') {
        expect(timeout).toHaveBeenCalledWith(20_000)
        expect(button(panel.close)).toBeDisabled()
        await act(async () =>
          deadline.abort(new DOMException('Timed out', 'TimeoutError'))
        )
        expect(button(panel.close)).toBeEnabled()
      }
      expect(screen.getByRole('alert')).toBeVisible()
      expect(checkbox).toBeDisabled()
      expect(newCampaign).toBeDisabled()
      status = {
        ...campaign,
        lots: {
          ...campaign.lots,
          en: { ...campaign.lots.en, status: 'sent', accepted: 3 },
        },
      }
      await act(async () => {
        await vi.advanceTimersByTimeAsync(1500)
      })
      expect(screen.getByText(panel.sent)).toBeVisible()
      if (failure === 'conflict') {
        expect(screen.getByRole('alert')).toBeVisible()
      } else {
        expect(screen.queryByRole('alert')).not.toBeInTheDocument()
      }
      expect(checkbox).toBeDisabled()
      expect(screen.getByLabelText(en.languages.es)).toBeEnabled()
      expect(callsTo(`${campaignPath}/send`)).toHaveLength(1)
      expect(callsTo(`${prefix}/campaigns`)).toHaveLength(0)
    }
  )

  it('discards the untouched snapshot before returning to the same draft, even if the admin makes no edits', async () => {
    let prepared = 0
    const emptyId = '4975c467-a29a-4059-847b-70ef756b69fb'
    const discard = Promise.withResolvers<Response>()
    fetchMarketing.mockImplementation(async (url, options) => {
      switch (url) {
        case `${prefix}/audience`:
          return Response.json({
            opted_in: prepared === 2 ? 5 : 0,
            total: 9,
            email_enabled: true,
          })
        case `${prefix}/translate`:
          return Response.json({ translations })
        case `${prefix}/preview`:
          return Response.json({ subject: 'Subject cs', html: '<p>Czech</p>' })
        case `${prefix}/campaigns`:
          prepared += 1
          return Response.json(
            prepared === 1 ? { ...campaign, id: emptyId, lots: {} } : campaign
          )
        case `${prefix}/campaigns/${emptyId}`:
          if (options?.method === 'DELETE') return discard.promise
          return Response.json({ ...campaign, id: emptyId, lots: {} })
        default:
          throw new Error('Unexpected request')
      }
    })
    show()
    await screen.findByText(/0 \/ 9/)
    input(panel.subject, translations.es.subject)
    input(panel.body, translations.es.body)
    fireEvent.click(button(panel.translate))
    await screen.findByLabelText(panel.translations)
    input(panel.translations, 'cs')
    fireEvent.click(button(panel.openSend))
    await screen.findByText(panel.empty)
    await closeDelivery()
    expect(screen.getByDisplayValue('Subject cs')).toHaveAttribute('readonly')
    expect(screen.getByDisplayValue('Body es')).toHaveAttribute('readonly')
    fireEvent.click(button(panel.preview))
    expect(await screen.findByTitle(panel.preview)).toHaveAttribute(
      'srcdoc',
      '<p>Czech</p>'
    )
    fireEvent.click(button(panel.openSend))
    await screen.findByRole('dialog')
    expect(prepared).toBe(1)
    await closeDelivery()
    await waitFor(() => expect(button(panel.backToDraft)).toBeEnabled())
    expect(
      screen.queryByRole('button', { name: panel.newCampaign })
    ).not.toBeInTheDocument()
    fireEvent.click(button(panel.backToDraft))
    expect(screen.getByDisplayValue('Subject cs')).toHaveAttribute('readonly')
    expect(button(panel.openSend)).toBeDisabled()
    expect(sessionStorage.getItem(`admin-marketing:${admin.id}`)).toBe(emptyId)
    await act(async () => discard.resolve(new Response(null, { status: 204 })))
    await waitFor(() =>
      expect(screen.getByDisplayValue('Subject cs')).not.toHaveAttribute(
        'readonly'
      )
    )
    expect(sessionStorage.length).toBe(0)
    fireEvent.click(button(panel.openSend))
    await screen.findByRole('dialog')
    const newSnapshot = JSON.parse(
      String(callsTo(`${prefix}/campaigns`)[1][1]?.body)
    )
    expect(newSnapshot.translations).toEqual(translations)
    expect(sessionStorage.getItem(`admin-marketing:${admin.id}`)).toBe(
      campaign.id
    )
    expect(screen.getByLabelText(en.languages.en)).toBeEnabled()
    await closeDelivery()
    expect(await screen.findByText(/5 \/ 9/)).toBeVisible()
    expect(callsTo(`${prefix}/audience`)).toHaveLength(3)
    expect(callsTo(`${prefix}/translate`)).toHaveLength(1)
    expect(callsTo(`${prefix}/campaigns/${emptyId}/send`)).toHaveLength(0)
  })

  it('keeps the edited translations after an expired snapshot and prepares a fresh ID only on confirmation', async () => {
    const newId = '4975c467-a29a-4059-847b-70ef756b69fb'
    const revalidation = Promise.withResolvers<Response>()
    let prepared = 0
    fetchMarketing.mockImplementation(async (url) => {
      if (url === `${prefix}/audience`) return audience()
      if (url === `${prefix}/translate`) return Response.json({ translations })
      if (url === `${prefix}/campaigns`) {
        prepared += 1
        return Response.json(
          prepared === 1 ? campaign : { ...campaign, id: newId }
        )
      }
      if (url === campaignPath) return revalidation.promise
      throw new Error('Unexpected request')
    })
    show()
    await writeDraft()
    await screen.findByLabelText(panel.translations)
    input(panel.translations, 'cs')
    fireEvent.change(screen.getByDisplayValue('Body cs'), {
      target: { value: 'Edited' },
    })
    fireEvent.click(button(panel.openSend))
    await screen.findByRole('dialog')
    await closeDelivery()
    fireEvent.click(button(panel.openSend))
    expect(screen.getByLabelText(en.languages.en)).toBeDisabled()
    await act(async () =>
      revalidation.resolve(new Response(null, { status: 404 }))
    )
    expect(screen.getByLabelText(en.languages.en)).toBeDisabled()
    await closeDelivery()
    fireEvent.click(button(panel.backToDraft))
    expect(sessionStorage.getItem(`admin-marketing:${admin.id}`)).toBeNull()
    expect(screen.getByDisplayValue('Edited')).not.toHaveAttribute('readonly')
    expect(screen.getByDisplayValue(translations.es.body)).not.toHaveAttribute(
      'readonly'
    )
    expect(prepared).toBe(1)
    const prepareButton = button(panel.openSend)
    fireEvent.click(prepareButton)
    fireEvent.click(prepareButton)
    await screen.findByRole('dialog')
    expect(prepared).toBe(2)
    const payload = JSON.parse(
      String(callsTo(`${prefix}/campaigns`)[1][1]?.body)
    )
    expect(payload.translations).toEqual({
      ...translations,
      cs: { ...translations.cs, body: 'Edited' },
    })
    expect(sessionStorage.getItem(`admin-marketing:${admin.id}`)).toBe(newId)
    expect(callsTo(campaignPath).map(([, opts]) => opts?.method)).toEqual([
      'GET',
    ])
    expect(callsTo(`${prefix}/translate`)).toHaveLength(1)
    expect(
      fetchMarketing.mock.calls.some(([url]) => url.endsWith('/send'))
    ).toBe(false)
  })

  it('keeps delivery available and retries only the audience read after a failed refresh', async () => {
    let reads = 0
    fetchMarketing.mockImplementation(async (url) => {
      if (url === `${prefix}/audience`) {
        reads += 1
        if (reads === 1) return audience()
        if (reads === 2) return new Response(null, { status: 503 })
        return Response.json({ opted_in: 7, total: 11, email_enabled: true })
      }
      if (url === `${prefix}/translate`) return Response.json({ translations })
      if (url === `${prefix}/campaigns` || url === campaignPath)
        return Response.json(campaign)
      throw new Error('Unexpected request')
    })
    show()
    await writeDraft()
    await screen.findByLabelText(panel.translations)
    fireEvent.click(button(panel.openSend))
    const dialog = await screen.findByRole('dialog')
    fireEvent.click(within(dialog).getByLabelText(en.languages.en))
    expect(button(formatPanel('confirmSend', { count: 3 }))).toBeEnabled()
    await closeDelivery()
    expect(await screen.findByRole('alert')).toBeVisible()
    expect(screen.getByText(/5 \/ 9/)).toBeVisible()
    fireEvent.click(button(en.common.retry))
    expect(await screen.findByText(/7 \/ 11/)).toBeVisible()
    expect(screen.queryByRole('alert')).not.toBeInTheDocument()
    fireEvent.click(button(panel.openSend))
    await waitFor(() =>
      expect(screen.getByLabelText(en.languages.en)).toBeEnabled()
    )
    expect(reads).toBe(3)
    expect(callsTo(`${prefix}/campaigns`)).toHaveLength(1)
  })

  it.each(['conflict', 'lost response'])(
    'reconciles a discard with a %s before allowing any edit or send',
    async (failure) => {
      const reconcile = Promise.withResolvers<Response>()
      fetchMarketing.mockImplementation(async (url, options) => {
        if (url === `${prefix}/audience`) return audience()
        if (url === `${prefix}/translate`)
          return Response.json({ translations })
        if (url === `${prefix}/campaigns`) return Response.json(campaign)
        if (url === campaignPath && options?.method === 'DELETE') {
          if (failure === 'conflict') return new Response(null, { status: 409 })
          throw new TypeError('Network error')
        }
        if (url === campaignPath) return reconcile.promise
        throw new Error('Unexpected request')
      })
      show()
      await writeDraft()
      await screen.findByLabelText(panel.translations)
      input(panel.translations, 'cs')
      fireEvent.click(button(panel.openSend))
      await screen.findByRole('dialog')
      await closeDelivery()
      fireEvent.click(button(panel.backToDraft))
      await screen.findByRole('alert')
      expect(button(panel.backToDraft)).toBeDisabled()
      expect(screen.getByDisplayValue('Subject cs')).toHaveAttribute('readonly')
      if (failure === 'conflict') {
        const alreadySent = {
          ...campaign,
          lots: {
            ...campaign.lots,
            es: { ...campaign.lots.es, status: 'sent', accepted: 2 },
          },
        }
        await act(async () => reconcile.resolve(Response.json(alreadySent)))
        expect(button(panel.newCampaign)).toBeEnabled()
        expect(
          screen.queryByRole('button', { name: panel.backToDraft })
        ).not.toBeInTheDocument()
        expect(sessionStorage.getItem(`admin-marketing:${admin.id}`)).toBe(
          campaign.id
        )
        expect(screen.getByDisplayValue('Subject cs')).toHaveAttribute(
          'readonly'
        )
      } else {
        await act(async () =>
          reconcile.resolve(new Response(null, { status: 404 }))
        )
        expect(sessionStorage.length).toBe(0)
        expect(screen.getByDisplayValue('Subject cs')).not.toHaveAttribute(
          'readonly'
        )
        expect(button(panel.openSend)).toBeEnabled()
      }
      expect(callsTo(campaignPath).map(([, opts]) => opts?.method)).toEqual([
        'DELETE',
        'GET',
      ])
      expect(callsTo(`${campaignPath}/send`)).toHaveLength(0)
      expect(callsTo(`${prefix}/campaigns`)).toHaveLength(1)
    }
  )

  it('deletes an untouched restored campaign before starting a blank campaign', async () => {
    sessionStorage.setItem(`admin-marketing:${admin.id}`, campaign.id)
    const discard = Promise.withResolvers<Response>()
    fetchMarketing.mockImplementation(async (url, options) => {
      if (url === `${prefix}/audience`) return audience()
      if (url === campaignPath && options?.method === 'DELETE') return discard.promise
      if (url === campaignPath) return Response.json(campaign)
      throw new Error('Unexpected request')
    })
    show()
    await waitFor(() => expect(button(panel.newCampaign)).toBeEnabled())
    fireEvent.click(button(panel.newCampaign))
    expect(screen.queryByLabelText(panel.subject)).not.toBeInTheDocument()
    await act(async () => discard.resolve(new Response(null, { status: 204 })))
    expect(screen.getByLabelText(panel.subject)).toHaveValue('')
    expect(sessionStorage.length).toBe(0)
    expect(callsTo(campaignPath).map(([, opts]) => opts?.method)).toEqual(['GET', 'DELETE'])
  })

  it('keeps unsent lots available after an interrupted batch and counts only deliverable recipients', async () => {
    const interrupted = {
      ...campaign,
      stopped: true,
      lots: {
        en: { status: 'stopped', accepted: 1, failed: 1, total: 3 },
        es: { status: 'pending', accepted: 0, failed: 1, total: 4 },
        fr: { status: 'pending', accepted: 0, failed: 1, total: 1 },
      },
    }
    sessionStorage.setItem(`admin-marketing:${admin.id}`, campaign.id)
    fetchMarketing.mockImplementation(async (url) => {
      if (url === `${prefix}/audience`) return audience()
      if (url === campaignPath || url === `${campaignPath}/send`) return Response.json(interrupted)
      throw new Error('Unexpected request')
    })
    show()
    fireEvent.click(await screen.findByRole('button', { name: panel.openSend }))
    const all = await screen.findByLabelText(panel.selectAll)
    await waitFor(() => expect(all).toBeEnabled())
    expect(screen.getByLabelText(en.languages.en)).toBeDisabled()
    expect(screen.getByLabelText(en.languages.fr)).toBeDisabled()
    expect(button(formatPanel('confirmSend', { count: 0 }))).toBeDisabled()
    fireEvent.click(all)
    await act(async () => {
      fireEvent.click(button(formatPanel('confirmSend', { count: 3 })))
    })
    expect(JSON.parse(String(callsTo(`${campaignPath}/send`)[0][1]?.body))).toEqual({ locales: ['es'] })
  })

  it('drops a late preparation response when the active account changes', async () => {
    const preparing = Promise.withResolvers<Response>()
    fetchMarketing.mockImplementation(async (url) => {
      if (url === `${prefix}/audience`) return audience()
      if (url === `${prefix}/translate`) return Response.json({ translations })
      if (url === `${prefix}/campaigns`) return preparing.promise
      throw new Error('Unexpected request')
    })
    show()
    await writeDraft()
    await screen.findByLabelText(panel.translations)
    fireEvent.click(button(panel.openSend))
    act(() => useAuthStore.setState({ user: { ...admin, id: 11 }, sessionVersion: 2 }))
    await act(async () => preparing.resolve(Response.json(campaign)))
    expect(screen.queryByRole('dialog')).not.toBeInTheDocument()
    expect(screen.getByLabelText(panel.subject)).toHaveValue('')
    expect(sessionStorage.length).toBe(0)
    expect(callsTo(`${campaignPath}/send`)).toHaveLength(0)
  })
})
