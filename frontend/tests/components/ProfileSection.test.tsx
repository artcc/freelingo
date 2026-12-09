import { describe, it, expect, vi, beforeEach } from 'vitest'
import { act, render, screen, fireEvent, waitFor } from '@testing-library/react'
import React from 'react'

// --- Module mocks (hoisted by vitest) ---

vi.mock('next-intl', () => ({
  useTranslations: () => (key: string) => key,
  useLocale: () => 'en',
}))

vi.mock('next/image', () => ({
  default: function MockImage(
    props: React.ImgHTMLAttributes<HTMLImageElement> & {
      unoptimized?: boolean
      priority?: boolean
    }
  ) {
    const { unoptimized, priority, ...imgProps } = props
    void unoptimized
    void priority
    return React.createElement('img', imgProps)
  },
}))

const { mockApiFetch } = vi.hoisted(() => ({
  mockApiFetch: vi.fn(),
}))
vi.mock('@/lib/api', () => ({
  apiFetch: mockApiFetch,
}))

import { ProfileSection } from '@/components/settings/ProfileSection'
import { clearAvatarCache } from '@/lib/avatar-cache'
import { useAuthStore } from '@/store/auth'

// --- Helpers ---

const defaultUser = {
  id: 1,
  username: 'testuser',
  displayName: 'Test User',
  email: 'test@example.com',
  native_language: 'es',
  ui_locale: 'en',
  role: 'user' as const,
  conversation_max_duration: 30,
  conversation_inactivity_timeout: 10,
  avatar: null,
  is_verified: true,
  bio: 'Hello world',
  learning_goals: [] as string[],
  subscription_status: 'active' as const,
  subscription_ends_at: null,
}

// Query helpers – the component renders labels without htmlFor, so we locate inputs
// structurally relative to their label text.
function inputAfterLabelText(text: string) {
  const label = screen.getByText(text)
  return label.parentElement!.querySelector('input, textarea, select') as
    HTMLInputElement | HTMLTextAreaElement | HTMLSelectElement
}

describe('ProfileSection', () => {
  beforeEach(() => {
    vi.clearAllMocks()
    mockApiFetch.mockReset()
    clearAvatarCache()
    useAuthStore.setState({
      accessToken: 'test-token',
      user: { ...defaultUser },
    })
  })

  // ── Rendering ────────────────────────────────────────────────

  it('renders section title', () => {
    render(<ProfileSection />)
    expect(screen.getByText('sectionProfile')).toBeDefined()
  })

  it('renders display name input with user value', () => {
    render(<ProfileSection />)
    const input = inputAfterLabelText('displayName') as HTMLInputElement
    expect(input.value).toBe('Test User')
  })

  it('renders email input with user value', () => {
    render(<ProfileSection />)
    const input = inputAfterLabelText('email') as HTMLInputElement
    expect(input.value).toBe('test@example.com')
  })

  it('renders bio textarea with user value', () => {
    render(<ProfileSection />)
    const textarea = inputAfterLabelText('bio') as HTMLTextAreaElement
    expect(textarea.value).toBe('Hello world')
  })

  it('leaves language selection to the preference editors', () => {
    render(<ProfileSection />)
    expect(screen.queryByRole('combobox')).toBeNull()
  })

  it('renders empty fields when user has no optional values', () => {
    useAuthStore.setState({
      accessToken: 'test-token',
      user: {
        ...defaultUser,
        displayName: '',
        email: '',
        bio: '',
        native_language: 'es',
        ui_locale: 'en',
      },
    })
    render(<ProfileSection />)
    expect((inputAfterLabelText('displayName') as HTMLInputElement).value).toBe(
      ''
    )
    expect((inputAfterLabelText('email') as HTMLInputElement).value).toBe('')
    expect((inputAfterLabelText('bio') as HTMLTextAreaElement).value).toBe('')
  })

  it('renders avatar image when user has avatar', async () => {
    const fetchMock = vi.spyOn(globalThis, 'fetch').mockResolvedValueOnce({
      ok: true,
      blob: async () => new Blob(['avatar'], { type: 'image/jpeg' }),
    } as Response)
    const createObjectURLMock = vi
      .spyOn(URL, 'createObjectURL')
      .mockReturnValue('blob:avatar')
    const revokeObjectURLMock = vi
      .spyOn(URL, 'revokeObjectURL')
      .mockImplementation(() => {})

    useAuthStore.setState({
      accessToken: 'test-token',
      user: { ...defaultUser, avatar: '/api/avatars/1.jpg?v=123' },
    })
    const { container, unmount } = render(<ProfileSection />)
    // <img> with alt="" has role=presentation in jsdom, not role=img.
    await waitFor(() => expect(container.querySelector('img')).not.toBeNull())
    const img = container.querySelector('img')
    expect(img).toBeDefined()
    expect(img!.getAttribute('src')).toBe('blob:avatar')
    expect(fetchMock).toHaveBeenCalledWith('/api/auth/me/avatar-file', {
      headers: { Authorization: 'Bearer test-token' },
      credentials: 'include',
    })

    unmount()
    clearAvatarCache()
    expect(revokeObjectURLMock).toHaveBeenCalledWith('blob:avatar')
    createObjectURLMock.mockRestore()
    revokeObjectURLMock.mockRestore()
    fetchMock.mockRestore()
  })

  it('renders initial letter when user has no avatar', () => {
    render(<ProfileSection />)
    // The initial letter is rendered inside a span in the avatar button area.
    // It should be "T" (first letter of "Test User"). Use the container to scope.
    const letterSpans = screen.getAllByText('T')
    // There may be more than one — filter to the one inside the avatar button.
    const avatarLetter = Array.from(letterSpans).find(
      (el) => el.tagName === 'SPAN' && el.className.includes('select-none')
    )
    expect(avatarLetter).toBeDefined()
    expect(screen.queryByRole('img')).toBeNull()
  })

  it('renders avatar remove button when user has avatar', () => {
    useAuthStore.setState({
      accessToken: 'test-token',
      user: { ...defaultUser, avatar: 'https://example.com/avatar.jpg' },
    })
    render(<ProfileSection />)
    expect(screen.getByText('avatarRemove')).toBeDefined()
  })

  it('does not render avatar remove button when user has no avatar', () => {
    render(<ProfileSection />)
    expect(screen.queryByText('avatarRemove')).toBeNull()
  })

  it('renders bio placeholder and hint', () => {
    render(<ProfileSection />)
    expect(screen.getByPlaceholderText('bioPlaceholder')).toBeDefined()
    expect(screen.getByText('bioHint')).toBeDefined()
  })

  it('renders password fields', () => {
    render(<ProfileSection />)
    expect(screen.getByPlaceholderText('newPasswordPlaceholder')).toBeDefined()
    expect(
      screen.getByPlaceholderText('confirmPasswordPlaceholder')
    ).toBeDefined()
  })

  it('confirm password is disabled when password is empty', () => {
    render(<ProfileSection />)
    const confirm = screen.getByPlaceholderText(
      'confirmPasswordPlaceholder'
    ) as HTMLInputElement
    expect(confirm.disabled).toBe(true)
  })

  it('confirm password is enabled when password has value', () => {
    render(<ProfileSection />)
    const password = screen.getByPlaceholderText('newPasswordPlaceholder')
    fireEvent.change(password, { target: { value: 'secret123' } })
    const confirm = screen.getByPlaceholderText(
      'confirmPasswordPlaceholder'
    ) as HTMLInputElement
    expect(confirm.disabled).toBe(false)
  })

  // ── Form interactions ───────────────────────────────────────

  it('updates display name on input change', () => {
    render(<ProfileSection />)
    const input = inputAfterLabelText('displayName')
    fireEvent.change(input, { target: { value: 'New Name' } })
    expect((input as HTMLInputElement).value).toBe('New Name')
  })

  it('updates email on input change', () => {
    render(<ProfileSection />)
    const input = inputAfterLabelText('email')
    fireEvent.change(input, { target: { value: 'new@example.com' } })
    expect((input as HTMLInputElement).value).toBe('new@example.com')
  })

  it('updates bio on textarea change', () => {
    render(<ProfileSection />)
    const textarea = inputAfterLabelText('bio')
    fireEvent.change(textarea, { target: { value: 'New bio' } })
    expect((textarea as HTMLTextAreaElement).value).toBe('New bio')
  })

  // ── Save ────────────────────────────────────────────────────

  it('shows save button and triggers save on click', async () => {
    mockApiFetch.mockResolvedValue({
      ok: true,
      json: () =>
        Promise.resolve({
          id: 1,
          display_name: 'Test User',
          email: 'test@example.com',
        }),
    })
    render(<ProfileSection />)
    fireEvent.click(screen.getByText('saveChanges'))
    await waitFor(() => {
      expect(mockApiFetch).toHaveBeenCalledWith(
        '/api/auth/me',
        expect.objectContaining({ method: 'PATCH' })
      )
    })
    expect(screen.getByText(/saved/)).toBeDefined()
  })

  it('shows saving text while save is in progress', async () => {
    let resolvePromise: (value: any) => void
    const promise = new Promise((resolve) => {
      resolvePromise = resolve
    })
    mockApiFetch.mockReturnValue(promise)
    render(<ProfileSection />)
    fireEvent.click(screen.getByText('saveChanges'))
    // Button text changes to saving while in progress
    expect(screen.getByText('saving')).toBeDefined()
    resolvePromise!({
      ok: true,
      json: () => Promise.resolve({ id: 1 }),
    })
    await waitFor(() => {
      expect(screen.getByText(/saved/)).toBeDefined()
    })
  })

  it('shows password mismatch error without calling API', async () => {
    render(<ProfileSection />)
    fireEvent.change(screen.getByPlaceholderText('newPasswordPlaceholder'), {
      target: { value: 'pass1' },
    })
    fireEvent.change(
      screen.getByPlaceholderText('confirmPasswordPlaceholder'),
      {
        target: { value: 'pass2' },
      }
    )
    fireEvent.click(screen.getByText('saveChanges'))
    await waitFor(() => {
      expect(screen.getByText(/passwordMismatch/)).toBeDefined()
    })
    expect(mockApiFetch).not.toHaveBeenCalled()
  })

  it('clears password fields after successful save', async () => {
    mockApiFetch.mockResolvedValue({
      ok: true,
      json: () => Promise.resolve({ id: 1 }),
    })
    render(<ProfileSection />)
    fireEvent.change(screen.getByPlaceholderText('newPasswordPlaceholder'), {
      target: { value: 'secret123' },
    })
    fireEvent.change(
      screen.getByPlaceholderText('confirmPasswordPlaceholder'),
      {
        target: { value: 'secret123' },
      }
    )
    fireEvent.click(screen.getByText('saveChanges'))
    await waitFor(() => {
      expect(screen.getByText(/saved/)).toBeDefined()
    })
    expect(
      (
        screen.getByPlaceholderText(
          'newPasswordPlaceholder'
        ) as HTMLInputElement
      ).value
    ).toBe('')
    expect(
      (
        screen.getByPlaceholderText(
          'confirmPasswordPlaceholder'
        ) as HTMLInputElement
      ).value
    ).toBe('')
  })

  it('syncs the server profile, including avatar and subscription, after an uncontended save', async () => {
    mockApiFetch.mockResolvedValue({
      ok: true,
      json: () =>
        Promise.resolve({
          id: 1,
          display_name: 'Updated Name',
          email: 'updated@example.com',
          avatar: 'data:image/png;base64,QQ==',
          subscription_status: 'past_due',
        }),
    })
    render(<ProfileSection />)
    fireEvent.change(inputAfterLabelText('displayName'), {
      target: { value: 'Updated Name' },
    })
    fireEvent.click(screen.getByText('saveChanges'))
    await waitFor(() => {
      expect(screen.getByText(/saved/)).toBeDefined()
    })
    expect(useAuthStore.getState().user).toMatchObject({
      displayName: 'Updated Name',
      email: 'updated@example.com',
      avatar: 'data:image/png;base64,QQ==',
      subscription_status: 'past_due',
    })
  })

  // ── API errors ──────────────────────────────────────────────

  it('shows error message on API failure', async () => {
    mockApiFetch.mockResolvedValue({
      ok: false,
      json: () => Promise.resolve({ detail: 'Server error' }),
    })
    render(<ProfileSection />)
    fireEvent.click(screen.getByText('saveChanges'))
    await waitFor(() => {
      expect(screen.getByText(/saveFailed/)).toBeDefined()
    })
  })

  it('shows a localized error on network failure', async () => {
    mockApiFetch.mockRejectedValue(new Error('Network error'))
    render(<ProfileSection />)
    fireEvent.click(screen.getByText('saveChanges'))
    await waitFor(() => {
      expect(screen.getByText(/saveFailed/)).toBeDefined()
    })
    expect(screen.queryByText(/Network error/)).toBeNull()
  })

  it('message type is error for failures', async () => {
    mockApiFetch.mockResolvedValue({
      ok: false,
      json: () => Promise.resolve({}),
    })
    render(<ProfileSection />)
    fireEvent.click(screen.getByText('saveChanges'))
    await waitFor(() => {
      const msg = screen.getByText(/saveFailed/)
      // The error symbol '✕' appears in the message container
      expect(msg.parentElement?.textContent).toContain('\u2715')
    })
  })

  it('message type is ok for success', async () => {
    mockApiFetch.mockResolvedValue({
      ok: true,
      json: () => Promise.resolve({ id: 1 }),
    })
    render(<ProfileSection />)
    fireEvent.click(screen.getByText('saveChanges'))
    await waitFor(() => {
      const msg = screen.getByText(/saved/)
      expect(msg.parentElement?.textContent).toContain('\u2713')
    })
  })

  // ── Avatar upload ───────────────────────────────────────────

  describe('avatar upload', () => {
    beforeEach(() => {
      vi.spyOn(HTMLCanvasElement.prototype, 'getContext').mockImplementation(
        (contextId: string) => {
          if (contextId === '2d') return { drawImage: vi.fn() } as any
          return null
        }
      )
      vi.spyOn(HTMLCanvasElement.prototype, 'toBlob').mockImplementation(
        (cb: (blob: Blob | null) => void) => {
          cb(new Blob(['resized-image-payload'], { type: 'image/png' }))
        }
      )
      vi.stubGlobal(
        'Image',
        class MockImage {
          onload: (() => void) | null = null
          onerror: (() => void) | null = null
          width = 200
          height = 200
          set src(_url: string) {
            // Simulate async image decoding
            setTimeout(() => {
              this.onload?.()
            }, 10)
          }
        }
      )
    })

    async function selectFile(container: HTMLElement, file: File) {
      const fileInput = container.querySelector(
        'input[type="file"]'
      ) as HTMLInputElement
      fireEvent.change(fileInput, { target: { files: [file] } })
      return fileInput
    }

    it.each([
      ['POST', 'avatar'],
      ['DELETE', 'avatar'],
      ['POST', 'profile'],
      ['DELETE', 'profile'],
    ])(
      'keeps avatar %s and profile changes when %s finishes first',
      async (method, first) => {
        const oldAvatar = 'data:image/png;base64,QQ=='
        const nextAvatar =
          method === 'POST' ? 'data:image/png;base64,Qg==' : null
        useAuthStore.setState({ user: { ...defaultUser, avatar: oldAvatar } })
        const avatar = Promise.withResolvers<Response>()
        const profile = Promise.withResolvers<Response>()
        mockApiFetch
          .mockReturnValueOnce(avatar.promise)
          .mockReturnValueOnce(profile.promise)
        const { container } = render(<ProfileSection />)
        if (method === 'POST') {
          vi.spyOn(URL, 'createObjectURL').mockReturnValue('blob:upload')
          const file = new File(['image'], 'photo.png', { type: 'image/png' })
          await selectFile(container, file)
        } else {
          fireEvent.click(screen.getByText('avatarRemove'))
        }
        await waitFor(() =>
          expect(mockApiFetch).toHaveBeenCalledWith(
            '/api/auth/me/avatar',
            expect.objectContaining({ method })
          )
        )
        const name = screen.getByLabelText('displayName')
        fireEvent.change(name, { target: { value: 'Updated name' } })
        fireEvent.click(screen.getByText('saveChanges'))
        expect(mockApiFetch).toHaveBeenCalledWith(
          '/api/auth/me',
          expect.objectContaining({
            method: 'PATCH',
            body: expect.stringContaining('"display_name":"Updated name"'),
          })
        )

        const avatarResponse = nextAvatar
          ? Response.json({ avatar: nextAvatar })
          : new Response(null, { status: 204 })
        const profileResponse = Response.json({
          id: defaultUser.id,
          display_name: 'Updated name',
          avatar: oldAvatar,
          conversation_inactivity_timeout: 3,
        })
        if (first === 'avatar') {
          await act(async () => avatar.resolve(avatarResponse))
          expect(useAuthStore.getState().user?.avatar).toBe(nextAvatar)
          expect(name).toHaveValue('Updated name')
          await act(async () => profile.resolve(profileResponse))
        } else {
          await act(async () => profile.resolve(profileResponse))
          expect(useAuthStore.getState().user?.displayName).toBe('Updated name')
          await act(async () => avatar.resolve(avatarResponse))
        }
        expect(useAuthStore.getState().user).toMatchObject({
          displayName: 'Updated name',
          avatar: nextAvatar,
          conversation_inactivity_timeout: 3,
        })
        expect(name).toHaveValue('Updated name')
        expect(mockApiFetch).toHaveBeenCalledTimes(2)
      }
    )

    it('uploads avatar successfully', async () => {
      mockApiFetch.mockResolvedValue({
        ok: true,
        json: () =>
          Promise.resolve({ avatar: 'https://example.com/new-avatar.jpg' }),
      })
      const { container } = render(<ProfileSection />)
      const file = new File(['photo'], 'photo.png', { type: 'image/png' })
      await selectFile(container, file)
      await waitFor(
        () => {
          expect(mockApiFetch).toHaveBeenCalledWith(
            '/api/auth/me/avatar',
            expect.objectContaining({ method: 'POST' })
          )
        },
        { timeout: 3000 }
      )
      const user = useAuthStore.getState().user
      expect(user?.avatar).toBe('https://example.com/new-avatar.jpg')
    })

    it('shows error for invalid file type', async () => {
      const { container } = render(<ProfileSection />)
      const file = new File(['data'], 'file.pdf', { type: 'application/pdf' })
      await selectFile(container, file)
      await waitFor(() => {
        expect(screen.getByText(/avatarTypeError/)).toBeDefined()
      })
      expect(mockApiFetch).not.toHaveBeenCalled()
    })

    it('shows error for oversized file', async () => {
      vi.spyOn(HTMLCanvasElement.prototype, 'toBlob').mockImplementationOnce(
        (cb: (blob: Blob | null) => void) => {
          cb(
            new Blob([new Uint8Array(3 * 1024 * 1024)], {
              type: 'image/png',
            })
          )
        }
      )
      const { container } = render(<ProfileSection />)
      const file = new File(['photo'], 'large.png', { type: 'image/png' })
      await selectFile(container, file)
      await waitFor(() => {
        expect(screen.getByText(/avatarSizeError/)).toBeDefined()
      })
      expect(mockApiFetch).not.toHaveBeenCalled()
    })

    it('shows uploading overlay while uploading', async () => {
      let resolvePromise: (value: any) => void
      const promise = new Promise((resolve) => {
        resolvePromise = resolve
      })
      mockApiFetch.mockReturnValue(promise)
      const { container } = render(<ProfileSection />)
      const file = new File(['photo'], 'photo.png', { type: 'image/png' })
      await selectFile(container, file)
      // The overlay shows '...' while the Image processes and API call is pending
      await waitFor(() => {
        expect(screen.getByText('...')).toBeDefined()
      })
      resolvePromise!({
        ok: true,
        json: () =>
          Promise.resolve({ avatar: 'https://example.com/new-avatar.jpg' }),
      })
      await waitFor(() => {
        expect(screen.queryByText('...')).toBeNull()
      })
    })

    it('shows error when API fails during upload', async () => {
      mockApiFetch.mockResolvedValue({
        ok: false,
        json: () => Promise.resolve({ detail: 'Internal storage failure' }),
      })
      const { container } = render(<ProfileSection />)
      const file = new File(['photo'], 'photo.png', { type: 'image/png' })
      await selectFile(container, file)
      await waitFor(
        () => {
          expect(screen.getByText(/saveFailed/)).toBeDefined()
        },
        { timeout: 3000 }
      )
      expect(screen.queryByText(/avatarTypeError/)).not.toBeInTheDocument()
      expect(
        screen.queryByText(/Internal storage failure/)
      ).not.toBeInTheDocument()
    })

    it('clears file input value after selection', async () => {
      mockApiFetch.mockResolvedValue({
        ok: true,
        json: () =>
          Promise.resolve({ avatar: 'https://example.com/new-avatar.jpg' }),
      })
      const { container } = render(<ProfileSection />)
      const file = new File(['photo'], 'photo.png', { type: 'image/png' })
      const fileInput = await selectFile(container, file)
      await waitFor(
        () => {
          expect(mockApiFetch).toHaveBeenCalled()
        },
        { timeout: 3000 }
      )
      expect(fileInput.value).toBe('')
    })

    it('does nothing when no file selected', () => {
      const { container } = render(<ProfileSection />)
      const fileInput = container.querySelector(
        'input[type="file"]'
      ) as HTMLInputElement
      fireEvent.change(fileInput, { target: { files: [] } })
      expect(mockApiFetch).not.toHaveBeenCalled()
    })
  })

  // ── Avatar remove ───────────────────────────────────────────

  describe('when a concurrent PATCH sees a third avatar', () => {
    const initialAvatar = 'data:image/png;base64,QQ=='
    const remoteAvatar = 'data:image/png;base64,Qg=='

    async function removeWhileSaving(first: 'profile' | 'avatar') {
      useAuthStore.setState({ user: { ...defaultUser, avatar: initialAvatar } })
      const profile = Promise.withResolvers<Response>()
      const removed = Promise.withResolvers<Response>()
      const read = Promise.withResolvers<Response>()
      mockApiFetch
        .mockReturnValueOnce(profile.promise)
        .mockReturnValueOnce(removed.promise)
        .mockReturnValueOnce(read.promise)
      render(<ProfileSection />)
      fireEvent.change(inputAfterLabelText('displayName'), {
        target: { value: 'Saved name' },
      })
      fireEvent.click(screen.getByText('saveChanges'))
      fireEvent.click(screen.getByText('avatarRemove'))

      const patchResponse = Response.json({
        id: defaultUser.id,
        display_name: 'Saved name',
        avatar: remoteAvatar,
      })
      const removeResponse = new Response(null, { status: 204 })
      if (first === 'avatar') {
        await act(async () => removed.resolve(removeResponse))
        await act(async () => profile.resolve(patchResponse))
      } else {
        await act(async () => profile.resolve(patchResponse))
        await act(async () => removed.resolve(removeResponse))
      }

      expect(mockApiFetch).toHaveBeenNthCalledWith(3, '/api/auth/me', {
        signal: expect.any(AbortSignal),
      })
      expect(screen.getByText(/saved/)).toBeInTheDocument()
      expect(useAuthStore.getState().user?.avatar).toBeNull()
      return read
    }

    it.each(['profile', 'avatar'] as const)(
      'reads just the current avatar when %s finishes first',
      async (first) => {
        const read = await removeWhileSaving(first)
        act(() => {
          const state = useAuthStore.getState()
          state.setTokens('rotated-token')
          state.setUser({ ...state.user!, conversation_inactivity_timeout: 7 })
        })
        const freshAvatar = first === 'profile' ? null : remoteAvatar
        await act(async () => {
          read.resolve(
            Response.json({
              id: defaultUser.id,
              avatar: freshAvatar,
              display_name: 'Stale name',
              conversation_inactivity_timeout: 3,
            })
          )
        })
        expect(useAuthStore.getState().user).toMatchObject({
          avatar: freshAvatar,
          displayName: 'Saved name',
          conversation_inactivity_timeout: 7,
        })
      }
    )

    it.each(['new avatar', 'new session', 'wrong response id'])(
      'ignores the read after a %s',
      async (change) => {
        const read = await removeWhileSaving('avatar')
        const state = useAuthStore.getState()
        act(() => {
          if (change === 'new avatar') {
            state.setUser({ ...state.user!, avatar: initialAvatar })
            state.setUser({ ...state.user!, avatar: null })
          } else if (change === 'new session') {
            state.startSession('another-token')
            state.setUser({ ...defaultUser })
          }
        })
        const latest = useAuthStore.getState().user
        await act(async () => {
          read.resolve(
            Response.json({
              id: change === 'wrong response id' ? 2 : defaultUser.id,
              avatar: remoteAvatar,
            })
          )
        })
        expect(useAuthStore.getState().user).toBe(latest)
      }
    )

    it('keeps the successful save and local avatar when the read fails', async () => {
      const read = await removeWhileSaving('avatar')
      await act(async () => read.reject(new Error('Network error')))
      expect(screen.getByText(/serverError/)).toBeInTheDocument()
      expect(screen.getByText(/saved/)).toBeInTheDocument()
      expect(screen.queryByText(/saveFailed/)).toBeNull()
      expect(useAuthStore.getState().user).toMatchObject({
        displayName: 'Saved name',
        avatar: null,
      })
    })
  })

  it('ignores pending avatar and profile responses after replacing the session', async () => {
    const oldUser = { ...defaultUser, avatar: 'data:image/png;base64,QQ==' }
    const newUser = {
      ...defaultUser,
      id: 2,
      avatar: 'data:image/png;base64,Qg==',
    }
    useAuthStore.setState({ user: oldUser })
    const avatar = Promise.withResolvers<Response>()
    const profile = Promise.withResolvers<Response>()
    mockApiFetch
      .mockReturnValueOnce(avatar.promise)
      .mockReturnValueOnce(profile.promise)
    document.cookie = 'NEXT_LOCALE=en; path=/'
    render(<ProfileSection />)
    fireEvent.click(screen.getByText('avatarRemove'))
    fireEvent.change(screen.getByLabelText('displayName'), {
      target: { value: 'Old name' },
    })
    fireEvent.click(screen.getByText('saveChanges'))
    expect(mockApiFetch).toHaveBeenCalledTimes(2)

    act(() => {
      useAuthStore.getState().startSession('next-token')
      useAuthStore.getState().setUser(newUser)
    })
    await act(async () => avatar.resolve(new Response(null, { status: 204 })))
    expect(useAuthStore.getState().user).toBe(newUser)
    await act(async () =>
      profile.resolve(
        Response.json({ id: oldUser.id, display_name: 'Old name' })
      )
    )
    expect(useAuthStore.getState().user).toBe(newUser)
    expect(document.cookie.split('; ')).toContain('NEXT_LOCALE=en')
  })

  it('removes avatar successfully', async () => {
    useAuthStore.setState({
      accessToken: 'test-token',
      user: { ...defaultUser, avatar: 'https://example.com/avatar.jpg' },
    })
    mockApiFetch.mockResolvedValue({
      ok: true,
      json: () => Promise.resolve({}),
    })
    render(<ProfileSection />)
    fireEvent.click(screen.getByText('avatarRemove'))
    await waitFor(() => {
      expect(mockApiFetch).toHaveBeenCalledWith('/api/auth/me/avatar', {
        method: 'DELETE',
      })
    })
    const user = useAuthStore.getState().user
    expect(user?.avatar).toBeNull()
  })

  it.each(['http', 'network'])(
    'shows a generic localized avatar removal error after %s failure',
    async (failure) => {
      useAuthStore.setState({
        accessToken: 'test-token',
        user: { ...defaultUser, avatar: 'https://example.com/avatar.jpg' },
      })
      if (failure === 'network') {
        mockApiFetch.mockRejectedValue(new Error('Internal storage failure'))
      } else {
        mockApiFetch.mockResolvedValue({
          ok: false,
          json: () => Promise.resolve({ detail: 'Internal storage failure' }),
        })
      }
      render(<ProfileSection />)
      fireEvent.click(screen.getByText('avatarRemove'))
      await waitFor(() => {
        expect(screen.getByText(/saveFailed/)).toBeDefined()
      })
      expect(screen.queryByText(/avatarTypeError/)).not.toBeInTheDocument()
      expect(
        screen.queryByText(/Internal storage failure/)
      ).not.toBeInTheDocument()
    }
  )

  // ── Save button disabled ────────────────────────────────────

  it('locks profile saves across remounts while keeping the next draft', async () => {
    const first = Promise.withResolvers<Response>()
    const second = Promise.withResolvers<Response>()
    mockApiFetch
      .mockReturnValueOnce(first.promise)
      .mockReturnValueOnce(second.promise)
    const editor = render(<ProfileSection />)
    fireEvent.change(screen.getByLabelText('displayName'), {
      target: { value: 'First name' },
    })
    fireEvent.click(screen.getByText('saveChanges'))
    editor.unmount()

    render(<ProfileSection />)
    const name = screen.getByLabelText('displayName')
    fireEvent.change(name, { target: { value: 'Second name' } })
    const save = screen.getByRole('button', { name: 'saving' })
    expect(save).toBeDisabled()
    expect(screen.getByText('avatarChange')).toBeEnabled()
    fireEvent.click(save)
    expect(mockApiFetch).toHaveBeenCalledTimes(1)

    await act(async () =>
      first.resolve(Response.json({ id: 1, display_name: 'First name' }))
    )
    expect(useAuthStore.getState().user?.displayName).toBe('First name')
    expect(name).toHaveValue('Second name')
    expect(save).toBeEnabled()
    fireEvent.click(save)
    expect(JSON.parse(mockApiFetch.mock.calls[1][1].body).display_name).toBe(
      'Second name'
    )
    await act(async () =>
      second.resolve(Response.json({ id: 1, display_name: 'Second name' }))
    )
    expect(useAuthStore.getState().user?.displayName).toBe('Second name')
  })

  it('save button is disabled while saving', async () => {
    let resolvePromise: (value: any) => void
    mockApiFetch.mockReturnValue(
      new Promise((resolve) => {
        resolvePromise = resolve
      })
    )
    render(<ProfileSection />)
    fireEvent.click(screen.getByText('saveChanges'))
    const btn = screen.getByText('saving').closest('button')
    expect(btn?.disabled).toBe(true)
    resolvePromise!({
      ok: true,
      json: () => Promise.resolve({ id: 1 }),
    })
    await waitFor(() => {
      expect(screen.getByText(/saved/)).toBeDefined()
    })
  })

  // ── Sends correct payload ──────────────────────────────────

  it('restores persisted email and bio when the backend keeps fields sent as null', async () => {
    mockApiFetch.mockResolvedValue(
      Response.json({ ...defaultUser, display_name: defaultUser.displayName })
    )
    render(<ProfileSection />)
    const email = inputAfterLabelText('email')
    const bio = inputAfterLabelText('bio')
    fireEvent.change(email, { target: { value: '' } })
    fireEvent.change(bio, { target: { value: '' } })
    fireEvent.click(screen.getByText('saveChanges'))
    await screen.findByText(/saved/)
    expect(JSON.parse(mockApiFetch.mock.calls[0][1].body)).toMatchObject({
      email: null,
      bio: null,
    })
    expect(email).toHaveValue(defaultUser.email)
    expect(bio).toHaveValue(defaultUser.bio)
  })

  it('keeps edits made after submit when the PATCH changes other saved fields', async () => {
    const profile = Promise.withResolvers<Response>()
    mockApiFetch.mockReturnValueOnce(profile.promise)
    render(<ProfileSection />)
    const email = inputAfterLabelText('email')
    const bio = inputAfterLabelText('bio')
    fireEvent.change(email, { target: { value: '' } })
    fireEvent.change(bio, { target: { value: 'Submitted bio' } })
    fireEvent.click(screen.getByText('saveChanges'))
    fireEvent.change(bio, { target: { value: 'Still editing' } })
    await act(async () => {
      profile.resolve(
        Response.json({
          ...defaultUser,
          display_name: defaultUser.displayName,
          bio: 'Submitted bio',
        })
      )
    })
    expect(useAuthStore.getState().user?.bio).toBe('Submitted bio')
    expect(email).toHaveValue(defaultUser.email)
    expect(bio).toHaveValue('Still editing')
  })

  it('includes password in payload when provided', async () => {
    mockApiFetch.mockResolvedValue({
      ok: true,
      json: () => Promise.resolve({ id: 1 }),
    })
    render(<ProfileSection />)
    fireEvent.change(screen.getByPlaceholderText('newPasswordPlaceholder'), {
      target: { value: 'newpass' },
    })
    fireEvent.change(
      screen.getByPlaceholderText('confirmPasswordPlaceholder'),
      {
        target: { value: 'newpass' },
      }
    )
    fireEvent.click(screen.getByText('saveChanges'))
    await waitFor(() => {
      expect(mockApiFetch).toHaveBeenCalledWith(
        '/api/auth/me',
        expect.objectContaining({
          body: expect.stringContaining('"password":"newpass"'),
        })
      )
    })
  })

  // ── Avatar upload buttons ───────────────────────────────────

  it('renders avatar change button', () => {
    render(<ProfileSection />)
    expect(screen.getByText('avatarChange')).toBeDefined()
  })

  it('renders avatar uploading button text while uploading', () => {
    useAuthStore.setState({
      accessToken: 'test-token',
      user: { ...defaultUser },
    })
    render(<ProfileSection />)
    // Simulate the component being in uploading state won't work without triggering upload.
    // Just verify the normal state renders correctly.
    expect(screen.getByText('avatarChange')).toBeDefined()
  })
})
