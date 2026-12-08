import { act, fireEvent, render, screen, waitFor } from '@testing-library/react'
import React from 'react'
import { beforeEach, describe, expect, it, vi } from 'vitest'

import AdminSystemPage from '@/app/(app)/admin/system/page'
import { SUPPORTED_LOCALES } from '@/lib/locales'

const mockApiFetch = vi.hoisted(() => vi.fn())

vi.mock('@/lib/api', () => ({ apiFetch: mockApiFetch }))
vi.mock('next-intl', () => ({
  useLocale: () => 'es',
  useTranslations:
    () => (key: string, values?: Record<string, string | number>) => {
      if (key === 'dashboardBanner.completion') {
        return `${values?.complete}/${values?.total} complete`
      }
      return key
    },
}))
vi.mock('next/link', () => ({
  default: ({
    children,
    href,
  }: React.AnchorHTMLAttributes<HTMLAnchorElement>) =>
    React.createElement('a', { href }, children),
}))
vi.mock('next/navigation', () => ({
  usePathname: () => '/admin/system',
}))

const generatedTranslations = Object.fromEntries(
  SUPPORTED_LOCALES.map((locale) => [
    locale,
    {
      title: `${locale} title`,
      subtitle: `${locale} subtitle`,
      description: `${locale} description`,
    },
  ])
)

describe('Admin system dashboard banner', () => {
  beforeEach(() => {
    mockApiFetch.mockReset()
    mockApiFetch.mockResolvedValueOnce(
      new Response(JSON.stringify(null), {
        status: 200,
        headers: { 'Content-Type': 'application/json' },
      })
    )
  })

  it('translates local source content and saves editable translations', async () => {
    mockApiFetch
      .mockResolvedValueOnce(
        new Response(JSON.stringify({ translations: generatedTranslations }), {
          status: 200,
          headers: { 'Content-Type': 'application/json' },
        })
      )
      .mockResolvedValueOnce(
        new Response(
          JSON.stringify({
            source_locale: 'es',
            is_active: true,
            revision: 2,
            translations: generatedTranslations,
            created_at: '2026-08-06T09:00:00Z',
            updated_at: '2026-08-06T10:00:00Z',
          }),
          { status: 200, headers: { 'Content-Type': 'application/json' } }
        )
      )

    render(<AdminSystemPage />)
    await screen.findByText('dashboardBanner.description')

    fireEvent.change(screen.getByLabelText('dashboardBanner.fieldTitle'), {
      target: { value: 'Aviso' },
    })
    fireEvent.change(screen.getByLabelText('dashboardBanner.fieldSubtitle'), {
      target: { value: 'Importante' },
    })
    fireEvent.change(
      screen.getByLabelText('dashboardBanner.fieldDescription'),
      {
        target: { value: 'Contenido' },
      }
    )
    fireEvent.click(screen.getByText('dashboardBanner.translate'))

    expect(await screen.findByDisplayValue('es title')).toBeInTheDocument()
    expect(mockApiFetch).toHaveBeenNthCalledWith(
      2,
      '/api/admin/dashboard-banner/translate',
      expect.objectContaining({
        body: JSON.stringify({
          source_locale: 'es',
          title: 'Aviso',
          subtitle: 'Importante',
          description: 'Contenido',
        }),
      })
    )

    fireEvent.change(screen.getByDisplayValue('es title'), {
      target: { value: 'Título corregido' },
    })
    fireEvent.click(screen.getByText('dashboardBanner.save'))

    await waitFor(() => expect(mockApiFetch).toHaveBeenCalledTimes(3))
    const saveOptions = mockApiFetch.mock.calls[2][1]
    expect(JSON.parse(saveOptions.body).translations.es.title).toBe(
      'Título corregido'
    )
    expect(JSON.parse(saveOptions.body).translations.tr.title).toBe('tr title')
    expect(JSON.parse(saveOptions.body).translations.sv.title).toBe('sv title')
    expect(JSON.parse(saveOptions.body).translations.da.title).toBe('da title')
    expect(JSON.parse(saveOptions.body).translations.fi.title).toBe('fi title')
    expect(JSON.parse(saveOptions.body).translations.hr.title).toBe('hr title')
    expect(JSON.parse(saveOptions.body).translations.ja.title).toBe('ja title')
    expect(JSON.parse(saveOptions.body).translations.ko.title).toBe('ko title')
    expect(JSON.parse(saveOptions.body).translations.cs.title).toBe('cs title')
    expect(await screen.findByText('dashboardBanner.saveSuccess')).toBeVisible()
  })

  it('uses the selected translation as source when changing the source locale', async () => {
    mockApiFetch.mockReset()
    mockApiFetch
      .mockResolvedValueOnce(
        new Response(
          JSON.stringify({
            source_locale: 'en',
            is_active: true,
            revision: 1,
            translations: generatedTranslations,
            updated_at: '2026-08-06T10:00:00Z',
          }),
          { status: 200, headers: { 'Content-Type': 'application/json' } }
        )
      )
      .mockResolvedValueOnce(
        new Response(JSON.stringify({ translations: generatedTranslations }), {
          status: 200,
          headers: { 'Content-Type': 'application/json' },
        })
      )

    render(<AdminSystemPage />)
    expect(await screen.findByText('20/20 complete')).toBeInTheDocument()
    expect(
      screen.getAllByLabelText('dashboardBanner.fieldTitle')[0]
    ).toHaveValue('en title')

    fireEvent.change(screen.getByLabelText('dashboardBanner.sourceLocale'), {
      target: { value: 'zh-Hant' },
    })
    expect(
      screen.getAllByLabelText('dashboardBanner.fieldTitle')[0]
    ).toHaveValue('zh-Hant title')
    fireEvent.click(screen.getByText('dashboardBanner.translate'))

    await waitFor(() => expect(mockApiFetch).toHaveBeenCalledTimes(2))
    expect(JSON.parse(mockApiFetch.mock.calls[1][1].body)).toEqual({
      source_locale: 'zh-Hant',
      title: 'zh-Hant title',
      subtitle: 'zh-Hant subtitle',
      description: 'zh-Hant description',
    })
  })

  it('loads a legacy announcement and requires missing locales before saving it', async () => {
    const missing = [
      'tr',
      'sv',
      'da',
      'fi',
      'hr',
      'zh-Hans',
      'zh-Hant',
      'ja',
      'ko',
      'cs',
    ]
    const legacyTranslations = Object.fromEntries(
      Object.entries(generatedTranslations).filter(
        ([locale]) => !missing.includes(locale)
      )
    )
    mockApiFetch.mockReset()
    mockApiFetch
      .mockResolvedValueOnce(
        new Response(
          JSON.stringify({
            source_locale: 'en',
            is_active: true,
            revision: 4,
            translations: { ...legacyTranslations, 'zh-Hans': null },
            updated_at: '2026-08-06T10:00:00Z',
          }),
          { status: 200, headers: { 'Content-Type': 'application/json' } }
        )
      )
      .mockResolvedValueOnce(
        new Response(
          JSON.stringify({
            source_locale: 'en',
            is_active: true,
            revision: 5,
            translations: generatedTranslations,
            updated_at: '2026-08-06T10:00:00Z',
          }),
          { status: 200, headers: { 'Content-Type': 'application/json' } }
        )
      )

    render(<AdminSystemPage />)

    expect(await screen.findByText('10/20 complete')).toBeVisible()
    for (const [index, code] of missing.entries()) {
      expect(screen.getByText('dashboardBanner.save')).toBeDisabled()
      fireEvent.change(
        screen.getByLabelText('dashboardBanner.editTranslation'),
        {
          target: { value: code },
        }
      )
      const translation = generatedTranslations[code]
      for (const [key, label] of [
        ['title', 'fieldTitle'],
        ['subtitle', 'fieldSubtitle'],
        ['description', 'fieldDescription'],
      ] as const) {
        const input = screen.getAllByLabelText('dashboardBanner.' + label)[1]
        expect(input).toHaveValue('')
        fireEvent.change(input, { target: { value: translation[key] } })
      }
      expect(screen.getByText(`${11 + index}/20 complete`)).toBeVisible()
    }
    fireEvent.click(screen.getByText('dashboardBanner.save'))
    await waitFor(() => expect(mockApiFetch).toHaveBeenCalledTimes(2))
    const saved = JSON.parse(mockApiFetch.mock.calls[1][1].body)
    expect(saved.translations).toEqual(generatedTranslations)
    expect(saved.source_locale).toBe('en')
  })

  it('locks the banner draft while a translation or save is pending', async () => {
    const banner = {
      revision: 1,
      source_locale: 'zh-Hans',
      is_active: true,
      translations: generatedTranslations,
      updated_at: '2026-08-06T10:00:00Z',
    }
    const preview = Promise.withResolvers<Response>()
    const save = Promise.withResolvers<Response>()
    mockApiFetch.mockReset()
    mockApiFetch
      .mockResolvedValueOnce(Response.json(banner))
      .mockReturnValueOnce(preview.promise)
      .mockReturnValueOnce(save.promise)
    render(<AdminSystemPage />)
    await screen.findByText('20/20 complete')
    const sourceLocale = screen.getByLabelText('dashboardBanner.sourceLocale')
    const saveButton = screen.getByText('dashboardBanner.save')
    const translateButton = screen.getByText('dashboardBanner.translate')
    const draftControls = [
      sourceLocale,
      screen.getByLabelText('dashboardBanner.editTranslation'),
      ...screen.getAllByRole('textbox'),
      screen.getByRole('checkbox'),
      translateButton,
      saveButton,
    ]

    fireEvent.click(translateButton)
    for (const control of draftControls) expect(control).toBeDisabled()
    await act(async () =>
      preview.resolve(Response.json({ translations: generatedTranslations }))
    )
    await screen.findByText('dashboardBanner.translateSuccess')
    for (const control of draftControls) expect(control).toBeEnabled()
    expect(sourceLocale).toHaveValue('zh-Hans')

    fireEvent.click(saveButton)
    for (const control of draftControls) expect(control).toBeDisabled()
    expect(JSON.parse(mockApiFetch.mock.calls[2][1].body)).toMatchObject({
      source_locale: 'zh-Hans',
      translations: generatedTranslations,
    })
    await act(async () => save.resolve(Response.json(banner)))
    await screen.findByText('dashboardBanner.saveSuccess')
    for (const control of draftControls) expect(control).toBeEnabled()
  })

  it('keeps source editor content when translation fails', async () => {
    mockApiFetch.mockResolvedValueOnce(new Response(null, { status: 500 }))
    render(<AdminSystemPage />)
    await screen.findByText('dashboardBanner.description')

    const title = screen.getByLabelText('dashboardBanner.fieldTitle')
    fireEvent.change(title, { target: { value: 'Keep this' } })
    fireEvent.change(screen.getByLabelText('dashboardBanner.fieldSubtitle'), {
      target: { value: 'Subtitle' },
    })
    fireEvent.change(
      screen.getByLabelText('dashboardBanner.fieldDescription'),
      {
        target: { value: 'Description' },
      }
    )
    fireEvent.click(screen.getByText('dashboardBanner.translate'))

    expect(await screen.findByRole('alert')).toHaveTextContent(
      'dashboardBanner.translateError'
    )
    expect(title).toHaveValue('Keep this')
  })

  it.each([
    ['missing Czech locale', undefined],
    ['missing description', { title: 'Nadpis', subtitle: 'Podnadpis' }],
    ['blank title', { ...generatedTranslations.cs, title: '  ' }],
    ['non-string subtitle', { ...generatedTranslations.cs, subtitle: 42 }],
  ])(
    'retains the draft and allows retry after a preview with %s',
    async (_case, czech) => {
      const legacy = { ...generatedTranslations }
      delete legacy.cs
      mockApiFetch.mockReset()
      mockApiFetch
        .mockResolvedValueOnce(
          Response.json({
            source_locale: 'en',
            is_active: true,
            revision: 1,
            translations: legacy,
          })
        )
        .mockResolvedValueOnce(
          Response.json({ translations: { ...legacy, cs: czech } })
        )
        .mockResolvedValueOnce(
          Response.json({ translations: generatedTranslations })
        )
      render(<AdminSystemPage />)
      await screen.findByText('19/20 complete')
      const titles = screen.getAllByLabelText('dashboardBanner.fieldTitle')
      fireEvent.change(titles[0], { target: { value: 'Unsaved source' } })
      const editor = screen.getByLabelText('dashboardBanner.editTranslation')
      fireEvent.change(editor, { target: { value: 'cs' } })
      fireEvent.change(titles[1], { target: { value: 'Koncept' } })
      const translate = screen.getByRole('button', {
        name: 'dashboardBanner.translate',
      })
      fireEvent.click(translate)

      expect(await screen.findByRole('alert')).toHaveTextContent(
        'dashboardBanner.translateError'
      )
      expect(titles[0]).toHaveValue('Unsaved source')
      expect(editor).toHaveValue('cs')
      expect(titles[1]).toHaveValue('Koncept')
      expect(screen.getByText('19/20 complete')).toBeVisible()
      expect(screen.getByText('dashboardBanner.save')).toBeDisabled()
      expect(translate).toBeEnabled()

      fireEvent.click(translate)
      await screen.findByText('dashboardBanner.translateSuccess')
      expect(screen.queryByRole('alert')).not.toBeInTheDocument()
      expect(screen.getByText('20/20 complete')).toBeVisible()
      expect(screen.getByText('dashboardBanner.save')).toBeEnabled()
      expect(editor).toHaveValue('en')
    }
  )
})
