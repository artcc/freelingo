import { describe, it, expect, vi, beforeEach } from 'vitest'
import { act, render, screen, fireEvent, waitFor } from '@testing-library/react'

// --- Module mocks (hoisted by vitest) ---

vi.mock('next-intl', () => ({
  useTranslations: () => (key: string) => key,
  useLocale: () => 'en',
}))

const { mockApiFetch } = vi.hoisted(() => ({
  mockApiFetch: vi.fn(),
}))
vi.mock('@/lib/api', () => ({
  apiFetch: mockApiFetch,
}))

import { ConversationSection } from '@/components/settings/ConversationSection'
import { createCheckout } from '@/lib/billing'
import { useAuthStore } from '@/store/auth'

const defaultUser = {
  id: 1,
  username: 'testuser',
  displayName: 'Test User',
  role: 'user' as const,
  conversation_max_duration: 1800,
  conversation_inactivity_timeout: 180,
  conversation_speech_pause: 0,
}

function savedBody() {
  return JSON.parse(mockApiFetch.mock.calls[0][1].body)
}

function pendingResponse() {
  const { promise, resolve } = Promise.withResolvers<Response>()
  mockApiFetch.mockReturnValueOnce(promise)
  return (body: unknown, status = 200) =>
    act(async () => resolve(Response.json(body, { status })))
}

describe('ConversationSection', () => {
  beforeEach(() => {
    vi.clearAllMocks()
    mockApiFetch.mockReset()
    mockApiFetch.mockResolvedValue({
      ok: true,
      json: async () => ({ ...defaultUser, conversation_speech_pause: 3000 }),
    })
    useAuthStore.getState().startSession('test-token')
    useAuthStore.getState().setUser({ ...defaultUser })
  })

  it('renders every end-of-turn pause option', () => {
    render(<ConversationSection />)

    expect(screen.getByText('conversationSpeechPause')).toBeDefined()
    expect(screen.getByText('speechPauseAuto')).toBeDefined()
    expect(screen.getByText('speechPauseSec1')).toBeDefined()
    expect(screen.getByText('speechPauseSec2')).toBeDefined()
    expect(screen.getByText('speechPauseSec3')).toBeDefined()
  })

  it('saves the selected pause', async () => {
    render(<ConversationSection />)

    const option = screen.getByRole('radio', { name: 'speechPauseSec3' })
    fireEvent.click(option)
    expect(option).toBeChecked()
    expect(screen.getByRole('radio', { name: 'speechPauseAuto' })).not.toBeChecked()
    fireEvent.click(screen.getByText('saveConversation'))

    await waitFor(() => expect(mockApiFetch).toHaveBeenCalledTimes(1))
    expect(savedBody().conversation_speech_pause).toBe(3000)
  })

  it('keeps the stored pause when another setting is saved', async () => {
    useAuthStore.setState({
      accessToken: 'test-token',
      user: { ...defaultUser, conversation_speech_pause: 2000 },
    })
    render(<ConversationSection />)

    fireEvent.click(screen.getByText('min15'))
    fireEvent.click(screen.getByText('saveConversation'))

    await waitFor(() => expect(mockApiFetch).toHaveBeenCalledTimes(1))
    expect(savedBody()).toMatchObject({
      conversation_max_duration: 900,
      conversation_speech_pause: 2000,
    })
  })

  it('sends automatic back to the API when the learner picks it', async () => {
    useAuthStore.setState({
      accessToken: 'test-token',
      user: { ...defaultUser, conversation_speech_pause: 3000 },
    })
    render(<ConversationSection />)

    fireEvent.click(screen.getByText('speechPauseAuto'))
    fireEvent.click(screen.getByText('saveConversation'))

    await waitFor(() => expect(mockApiFetch).toHaveBeenCalledTimes(1))
    expect(savedBody().conversation_speech_pause).toBe(0)
  })

  it('keeps all controls locked across remounts until the original PATCH settles', async () => {
    const finish = pendingResponse()
    const editor = render(<ConversationSection />)
    fireEvent.click(screen.getByText('min15'))
    fireEvent.click(screen.getByText('saveConversation'))
    editor.unmount()
    render(<ConversationSection />)
    act(() => useAuthStore.getState().setTokens('rotated-token'))
    for (const control of [...screen.getAllByRole('radio'), ...screen.getAllByRole('button')]) {
      expect(control).toBeDisabled()
      fireEvent.click(control)
    }
    expect(mockApiFetch).toHaveBeenCalledTimes(1)

    await finish({ ...defaultUser, conversation_max_duration: 900 })
    expect(useAuthStore.getState().user?.conversation_max_duration).toBe(900)
    const finishNext = pendingResponse()
    fireEvent.click(screen.getByText('min5'))
    fireEvent.click(screen.getByText('saveConversation'))
    expect(JSON.parse(mockApiFetch.mock.calls[1][1].body)).toEqual({
      conversation_max_duration: 900,
      conversation_inactivity_timeout: 300,
      conversation_speech_pause: 0,
    })
    await finishNext({
      ...defaultUser,
      conversation_max_duration: 900,
      conversation_inactivity_timeout: 300,
    })
  })

  it('keeps the submitted choices available for retry after a failed PATCH', async () => {
    const finish = pendingResponse()
    const revisions = useAuthStore.getState().preferenceRevisions
    render(<ConversationSection />)
    fireEvent.click(screen.getByText('min15'))
    fireEvent.click(screen.getByText('min1'))
    fireEvent.click(screen.getByText('speechPauseSec1'))
    fireEvent.click(screen.getByText('saveConversation'))
    for (const name of ['min30', 'min3', 'speechPauseAuto']) {
      const option = screen.getByRole('radio', { name })
      expect(option).toBeDisabled()
      fireEvent.click(option)
    }
    await finish({}, 500)
    expect(screen.getByText(/saveFailed/)).toBeInTheDocument()
    expect(useAuthStore.getState().preferenceRevisions).toEqual(revisions)
    const retry = pendingResponse()
    fireEvent.click(screen.getByText('saveConversation'))
    expect(JSON.parse(mockApiFetch.mock.calls[1][1].body)).toEqual(savedBody())
    await retry({ ...defaultUser, ...savedBody() })
  })

  it.each(['new login', 'changed account'])(
    'ignores the old response and preserves the new lock after a %s',
    async (change) => {
      const finishOld = pendingResponse()
      render(<ConversationSection />)
      fireEvent.click(screen.getByText('min15'))
      fireEvent.click(screen.getByText('saveConversation'))
      const next = { ...defaultUser, id: change === 'new login' ? 1 : 2 }
      act(() => {
        if (change === 'new login') {
          useAuthStore.getState().startSession('next-token')
        }
        useAuthStore.getState().setUser(next)
      })
      const finishNew = pendingResponse()
      fireEvent.click(screen.getByText('min5'))
      fireEvent.click(screen.getByText('saveConversation'))
      const revisions = useAuthStore.getState().preferenceRevisions
      await finishOld({ ...defaultUser, conversation_max_duration: 900 })
      expect(useAuthStore.getState().user).toEqual(next)
      expect(useAuthStore.getState().preferenceRevisions).toEqual(revisions)
      expect(screen.getByText('saving')).toBeDisabled()
      await finishNew({ ...next, conversation_inactivity_timeout: 300 })
      expect(screen.getByText('saveConversation')).toBeEnabled()
      expect(
        useAuthStore.getState().user?.conversation_inactivity_timeout
      ).toBe(300)
    }
  )

  it('preserves confirmed timings when an earlier billing /me read arrives last', async () => {
    mockApiFetch.mockResolvedValueOnce(
      Response.json({ detail: 'subscription_already_active' }, { status: 409 })
    )
    const finishRead = pendingResponse()
    const checkout = createCheckout('monthly', new AbortController().signal)
    await waitFor(() => expect(mockApiFetch).toHaveBeenCalledTimes(2))

    render(<ConversationSection />)
    const finishSave = pendingResponse()
    fireEvent.click(screen.getByText('min15'))
    fireEvent.click(screen.getByText('min5'))
    fireEvent.click(screen.getByText('speechPauseSec2'))
    fireEvent.click(screen.getByText('saveConversation'))
    const timings = {
      conversation_max_duration: 900,
      conversation_inactivity_timeout: 300,
      conversation_speech_pause: 2000,
    }
    await finishSave({ ...defaultUser, ...timings })
    await finishRead({ ...defaultUser, subscription_status: 'active' })
    await expect(checkout).resolves.toBeNull()
    expect(useAuthStore.getState().user).toMatchObject({
      ...timings,
      subscription_status: 'active',
    })

    const current = useAuthStore.getState()
    act(() => current.setUser(defaultUser, current.preferenceRevisions))
    expect(useAuthStore.getState().user).toEqual(defaultUser)
  })
})
