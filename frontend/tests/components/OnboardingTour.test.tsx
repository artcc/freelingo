import React from 'react'
import {
  act,
  cleanup,
  fireEvent,
  render,
  screen,
  waitFor,
} from '@testing-library/react'
import { NextIntlClientProvider } from 'next-intl'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import OnboardingTour from '@/components/tour/OnboardingTour'
import WhatsNew from '@/components/whats-new/WhatsNew'
import { useAuthStore } from '@/store/auth'
import { useConfigStore } from '@/store/config'
import cs from '../../../messages/cs.json'
import es from '../../../messages/es.json'
import ja from '../../../messages/ja.json'
import ko from '../../../messages/ko.json'

vi.mock('@/components/lingu/LinguAvatar', () => ({
  default: ({ animation }: { animation: string }) => (
    <div data-testid="lingu" data-animation={animation} />
  ),
}))

class MockAudio {
  static instances: MockAudio[] = []
  onended: (() => void) | null = null
  onerror: (() => void) | null = null
  play = vi.fn().mockResolvedValue(undefined)
  pause = vi.fn()
  constructor() {
    MockAudio.instances.push(this)
  }
}

function audioResponse() {
  return new Response(new Blob(['ID3audio'], { type: 'audio/mpeg' }))
}

const catalogs = { cs, es, ja, ko }

function showTour(withNews = false, locale: keyof typeof catalogs = 'es') {
  return render(
    <NextIntlClientProvider locale={locale} messages={catalogs[locale]}>
      <OnboardingTour />
      {withNews && <WhatsNew />}
    </NextIntlClientProvider>
  )
}

beforeEach(() => {
  useConfigStore.setState(
    { ...useConfigStore.getInitialState(), loaded: true },
    true
  )
  localStorage.clear()
  MockAudio.instances = []
  useAuthStore.setState({ accessToken: 'test-token', user: null })
  vi.stubGlobal('Audio', MockAudio)
  vi.stubGlobal('fetch', vi.fn().mockResolvedValue(audioResponse()))
  vi.spyOn(URL, 'createObjectURL').mockReturnValue('blob:tour-audio')
  vi.spyOn(URL, 'revokeObjectURL').mockImplementation(() => {})
})

afterEach(() => {
  cleanup()
  vi.unstubAllGlobals()
})

describe('dashboard tour', () => {
  it.each(['complete', 'skip'])(
    'reports a tour start and its %s outcome without step content',
    async (outcome) => {
      useConfigStore.setState({ analyticsEnabled: true })
      showTour()
      await screen.findByRole('dialog')
      if (outcome === 'complete') {
        for (let i = 0; i < 6; i++)
          fireEvent.click(screen.getByRole('button', { name: es.tour.next }))
        fireEvent.click(screen.getByRole('button', { name: es.tour.done }))
      } else {
        fireEvent.click(screen.getByRole('button', { name: es.tour.skip }))
      }
      const events = vi
        .mocked(fetch)
        .mock.calls.map(([, options]) => JSON.parse(String(options?.body)))
      expect(events.map((event) => event.event)).toEqual([
        'tour_started',
        outcome === 'complete' ? 'tour_completed' : 'tour_skipped',
      ])
      expect(
        events.every(
          (event) =>
            Object.keys(event).sort().join(',') === 'event,operation_id'
        )
      ).toBe(true)
    }
  )

  it('reopens all seven steps after legacy completion and defers the news modal', async () => {
    localStorage.setItem('fl_tour_done', '1')
    showTour(true)
    const dialog = await screen.findByRole('dialog', {
      name: es.tour.step1.title,
    })
    expect(dialog).toHaveAccessibleDescription(es.tour.step1.desc)
    expect(screen.getByTestId('lingu')).toHaveAttribute(
      'data-animation',
      'saludo'
    )
    expect(screen.queryByText(es.whatsNew.title)).not.toBeInTheDocument()
    await waitFor(() =>
      expect(
        screen.getByRole('heading', { name: es.tour.step1.title })
      ).toHaveFocus()
    )
    for (let i = 0; i < 5; i++)
      fireEvent.click(screen.getByRole('button', { name: es.tour.next }))
    expect(screen.getByText(es.tour.step6.desc)).toBeVisible()
    expect(screen.getByText(es.games.detectiveTitle)).toBeVisible()
    expect(screen.getByText(es.games.sentenceOrderTitle)).toBeVisible()
    expect(screen.getByText(es.games.vocabularyPairsTitle)).toBeVisible()
    expect(screen.getByTestId('lingu')).toHaveAttribute(
      'data-animation',
      'animando'
    )
    fireEvent.click(screen.getByRole('button', { name: es.tour.prev }))
    expect(
      screen.getByRole('heading', { name: es.tour.step5.title })
    ).toHaveFocus()
    fireEvent.click(screen.getByRole('button', { name: es.tour.next }))
    expect(
      screen.getByRole('heading', { name: es.tour.step6.title })
    ).toHaveFocus()
    expect(screen.getByTestId('lingu')).toHaveAttribute(
      'data-animation',
      'reposo'
    )
    fireEvent.click(screen.getByRole('button', { name: es.tour.next }))
    expect(screen.getByTestId('lingu')).toHaveAttribute(
      'data-animation',
      'celebracion'
    )
    expect(fetch).not.toHaveBeenCalled()
    fireEvent.click(screen.getByRole('button', { name: es.tour.done }))
    await waitFor(() =>
      expect(screen.queryByRole('dialog')).not.toBeInTheDocument()
    )
    expect(localStorage.getItem('fl_tour_done_v2')).toBe('1')
    expect(screen.queryByText(es.whatsNew.title)).not.toBeInTheDocument()
  })

  it.each(['ja', 'ko', 'cs'] as const)(
    'narrates the %s UI text with the selected voice after a manual click',
    async (locale) => {
      useConfigStore.setState({ ttsProvider: 'openai' })
      localStorage.setItem('tts_voice', 'female')
      showTour(false, locale)
      const { tour } = catalogs[locale]
      const listen = await screen.findByRole('button', { name: tour.listen })
      expect(fetch).not.toHaveBeenCalled()
      fireEvent.click(listen)
      await waitFor(() => expect(MockAudio.instances).toHaveLength(1))
      expect(fetch).toHaveBeenCalledWith(
        `/api/tts/tour/${locale}/step1`,
        expect.objectContaining({
          method: 'POST',
          body: JSON.stringify({ text: tour.step1.desc, voice: 'female' }),
        })
      )
      await waitFor(() =>
        expect(screen.getByTestId('lingu')).toHaveAttribute(
          'data-animation',
          'hablando'
        )
      )
      act(() => MockAudio.instances[0].onended?.())
      expect(screen.getByTestId('lingu')).toHaveAttribute(
        'data-animation',
        'reposo'
      )
      expect(URL.revokeObjectURL).toHaveBeenCalledWith('blob:tour-audio')
    }
  )

  it('uses the Gemini preference for tour narration and preserves the OpenAI preference', async () => {
    useConfigStore.setState({ ttsProvider: 'gemini' })
    localStorage.setItem('tts_voice', 'female')
    localStorage.setItem('gemini_tts_voice', 'male')
    showTour()
    fireEvent.click(await screen.findByRole('button', { name: es.tour.listen }))
    await waitFor(() => expect(MockAudio.instances).toHaveLength(1))
    expect(fetch).toHaveBeenCalledWith(
      '/api/tts/tour/es/step1',
      expect.objectContaining({
        method: 'POST',
        body: JSON.stringify({ text: es.tour.step1.desc, voice: 'male' }),
      })
    )
    expect(localStorage.getItem('tts_voice')).toBe('female')
  })

  it('stops playback when changing steps and does not autoplay the next one', async () => {
    showTour()
    fireEvent.click(await screen.findByRole('button', { name: es.tour.listen }))
    await waitFor(() =>
      expect(screen.getByTestId('lingu')).toHaveAttribute(
        'data-animation',
        'hablando'
      )
    )
    const audio = MockAudio.instances[0]
    fireEvent.click(screen.getByRole('button', { name: es.tour.next }))
    expect(audio.pause).toHaveBeenCalled()
    expect(audio.onended).toBeNull()
    expect(URL.revokeObjectURL).toHaveBeenCalledWith('blob:tour-audio')
    expect(screen.getByTestId('lingu')).toHaveAttribute(
      'data-animation',
      'reposo'
    )
    expect(fetch).toHaveBeenCalledTimes(1)
  })

  it('discards a late audio response after navigation', async () => {
    let resolve!: (response: Response) => void
    vi.mocked(fetch).mockReturnValue(
      new Promise((done) => {
        resolve = done
      })
    )
    showTour()
    fireEvent.click(await screen.findByRole('button', { name: es.tour.listen }))
    const signal = vi.mocked(fetch).mock.calls[0][1]?.signal
    fireEvent.click(screen.getByRole('button', { name: es.tour.next }))
    expect(signal?.aborted).toBe(true)
    await act(async () => resolve(audioResponse()))
    expect(MockAudio.instances).toHaveLength(0)
    expect(screen.getByTestId('lingu')).toHaveAttribute(
      'data-animation',
      'reposo'
    )
  })

  it('stops playback on close and restores focus', async () => {
    const opener = document.createElement('button')
    document.body.appendChild(opener)
    opener.focus()
    showTour()
    fireEvent.click(await screen.findByRole('button', { name: es.tour.listen }))
    await waitFor(() => expect(MockAudio.instances).toHaveLength(1))
    fireEvent.keyDown(screen.getByRole('dialog'), { key: 'Escape' })
    expect(MockAudio.instances[0].pause).toHaveBeenCalled()
    await waitFor(() =>
      expect(screen.queryByRole('dialog')).not.toBeInTheDocument()
    )
    await waitFor(() => expect(opener).toHaveFocus())
    opener.remove()
  })

  it('keeps navigation available after audio failure and permits retry', async () => {
    vi.mocked(fetch).mockResolvedValueOnce(new Response('', { status: 503 }))
    showTour()
    fireEvent.click(await screen.findByRole('button', { name: es.tour.listen }))
    expect(await screen.findByText(es.tour.audioError)).toBeVisible()
    expect(screen.getByRole('button', { name: es.tour.next })).toBeEnabled()
    fireEvent.click(screen.getByRole('button', { name: es.common.retry }))
    await waitFor(() =>
      expect(screen.getByTestId('lingu')).toHaveAttribute(
        'data-animation',
        'hablando'
      )
    )
  })

  it('respects the current completion flag and allows the news modal instead', async () => {
    localStorage.setItem('fl_tour_done_v2', '1')
    const visit = showTour(true)
    expect(
      await screen.findByRole('dialog', { name: es.whatsNew.title })
    ).toBeVisible()
    expect(
      screen.queryByRole('dialog', { name: es.tour.step1.title })
    ).not.toBeInTheDocument()
    fireEvent.click(
      screen.getByRole('button', { name: `${es.whatsNew.cta} →` })
    )
    await waitFor(() =>
      expect(screen.queryByRole('dialog')).not.toBeInTheDocument()
    )
    visit.unmount()
    showTour(true)
    expect(screen.queryByRole('dialog')).not.toBeInTheDocument()
    expect(fetch).not.toHaveBeenCalled()
  })
})
