import { beforeEach, describe, expect, it, vi } from 'vitest'
import {
  act,
  fireEvent,
  render,
  screen,
  waitFor,
  within,
} from '@testing-library/react'

const { mockApiFetch, translate } = vi.hoisted(() => ({
  mockApiFetch: vi.fn(),
  translate: (key: string) => key,
}))

vi.mock('next-intl', () => ({
  useLocale: () => 'en',
  useTranslations: () => translate,
}))

vi.mock('@/lib/api', () => ({
  apiFetch: mockApiFetch,
}))

import FeedbackPage from '@/app/(app)/feedback/page'
import { useAuthStore } from '@/store/auth'

function jsonResponse(data: unknown, status = 200) {
  return new Response(JSON.stringify(data), {
    status,
    headers: { 'Content-Type': 'application/json' },
  })
}

const ownedEntry = {
  id: 10,
  type: 'feature',
  title: 'Add focused practice',
  description: 'A suggestion.',
  status: 'pending',
  author: { id: 1, username: 'student', display_name: 'Student' },
  vote_count: 0,
  voted_by_me: false,
  unread_by_me: false,
  comment_count: 0,
  created_at: '2026-07-04T10:00:00',
}
const ownedList = { items: [ownedEntry], total: 1, skip: 0, limit: 20 }
const deleteName = `deleteEntryConfirmTitle: ${ownedEntry.title}`

describe('FeedbackPage unread labels', () => {
  beforeEach(() => {
    mockApiFetch.mockReset()
    useAuthStore.setState({
      accessToken: 'test-token',
      user: {
        id: 1,
        username: 'student',
        displayName: 'Student',
        email: 'student@example.com',
        native_language: 'en',
        ui_locale: 'en',
        role: 'user',
        avatar: null,
        is_verified: true,
        bio: null,
        learning_goals: [],
        conversation_max_duration: 30,
        conversation_inactivity_timeout: 3,
        subscription_status: 'active',
        subscription_ends_at: null,
      },
    })
  })

  it('renders the unread label beside a feedback status badge', async () => {
    mockApiFetch.mockResolvedValue(
      jsonResponse({
        items: [
          {
            id: 10,
            type: 'feature',
            title: 'Add focused practice',
            description: 'A suggestion with unread activity.',
            status: 'pending',
            author: {
              id: 2,
              username: 'other',
              display_name: 'Other User',
            },
            vote_count: 3,
            voted_by_me: false,
            unread_by_me: true,
            comment_count: 1,
            created_at: '2026-07-04T10:00:00',
          },
        ],
        total: 1,
        skip: 0,
        limit: 20,
      })
    )

    render(<FeedbackPage />)

    await waitFor(() => expect(screen.getByText('unread')).toBeDefined())
    expect(screen.getAllByText('statusPending').length).toBeGreaterThan(0)
    expect(
      screen.getByRole('button', { name: 'Add focused practice' }).tagName
    ).toBe('BUTTON')
  })

  it('keeps opening, voting and deleting independent and updates the vote label', async () => {
    mockApiFetch
      .mockResolvedValueOnce(jsonResponse(ownedList))
      .mockResolvedValueOnce(jsonResponse({ voted: true, vote_count: 1 }))

    render(<FeedbackPage />)
    const voteButton = await screen.findByRole('button', { name: 'voteAction' })
    const open = screen.getByRole('button', { name: 'Add focused practice' })
    const remove = screen.getByRole('button', { name: deleteName })
    expect(voteButton).toHaveAttribute('aria-pressed', 'false')
    expect(open).not.toContainElement(voteButton)
    expect(open).not.toContainElement(remove)
    expect(voteButton).toHaveAttribute('title', 'voteAction')
    fireEvent.click(voteButton)
    expect(
      await screen.findByRole('button', { name: 'removeVoteAction' })
    ).toHaveAttribute('title', 'removeVoteAction')
    expect(voteButton).toHaveAttribute('aria-pressed', 'true')
    expect(mockApiFetch).toHaveBeenCalledTimes(2)
    fireEvent.click(remove)
    expect(screen.getByRole('alertdialog')).toBeVisible()
    fireEvent.click(
      within(screen.getByRole('alertdialog')).getByRole('button', {
        name: 'cancel',
      })
    )
    mockApiFetch
      .mockResolvedValueOnce(jsonResponse({}))
      .mockResolvedValueOnce(jsonResponse({ items: [] }))
    fireEvent.click(open)
    expect(
      screen.getByRole('heading', { name: ownedEntry.title })
    ).toBeVisible()
    mockApiFetch.mockResolvedValueOnce(jsonResponse({}, 503))
    fireEvent.click(screen.getByRole('button', { name: deleteName }))
    const dialog = screen.getByRole('alertdialog')
    const confirm = within(dialog).getByRole('button', {
      name: 'deleteEntryConfirm',
    })
    fireEvent.click(confirm)
    expect(confirm).toBeDisabled()
    expect(await within(dialog).findByRole('alert')).toHaveTextContent(
      'errorSubmit'
    )
    expect(confirm).toBeEnabled()
  })

  it('shows a failed list deletion inside the confirmation and retries it once', async () => {
    let finish!: (response: Response) => void
    mockApiFetch
      .mockResolvedValueOnce(jsonResponse(ownedList))
      .mockResolvedValueOnce(jsonResponse({}, 503))
      .mockReturnValueOnce(
        new Promise<Response>((resolve) => {
          finish = resolve
        })
      )
      .mockResolvedValueOnce(
        jsonResponse({ ...ownedList, items: [], total: 0 })
      )
    render(<FeedbackPage />)
    fireEvent.click(await screen.findByRole('button', { name: deleteName }))
    const dialog = within(screen.getByRole('alertdialog'))
    const confirm = dialog.getByRole('button', { name: 'deleteEntryConfirm' })
    fireEvent.click(confirm)
    expect(await dialog.findByRole('alert')).toHaveTextContent(
      'feedbackDeleteError'
    )
    fireEvent.click(confirm)
    expect(dialog.queryByRole('alert')).not.toBeInTheDocument()
    expect(confirm).toBeDisabled()
    fireEvent.click(confirm)
    await act(async () => finish(new Response(null, { status: 204 })))
    expect(screen.queryByRole('alertdialog')).not.toBeInTheDocument()
    expect(
      screen.queryByRole('button', { name: ownedEntry.title })
    ).not.toBeInTheDocument()
    const deletions = mockApiFetch.mock.calls.filter(
      ([url, opts]) => url === '/api/feedback/10' && opts?.method === 'DELETE'
    )
    expect(deletions).toHaveLength(2)
  })

  it('reconciles an already deleted comment from the entry detail', async () => {
    const comment = {
      id: 22,
      entry_id: ownedEntry.id,
      author: { id: 1, username: 'student', display_name: 'Student' },
      body: 'An old note',
      created_at: '2026-07-04T10:00:00',
    }
    mockApiFetch.mockImplementation(
      async (url: string, options?: RequestInit) => {
        if (url.startsWith('/api/feedback?'))
          return jsonResponse({
            ...ownedList,
            items: [{ ...ownedEntry, comment_count: 1 }],
          })
        if (url === '/api/feedback/10/read') return jsonResponse({})
        if (url === '/api/feedback/10/comments')
          return jsonResponse({ items: [comment] })
        if (
          url === '/api/feedback/10/comments/22' &&
          options?.method === 'DELETE'
        )
          return jsonResponse({}, 404)
        if (url === '/api/feedback/10')
          return jsonResponse({ ...ownedEntry, comment_count: 0, comments: [] })
        return jsonResponse({}, 404)
      }
    )

    render(<FeedbackPage />)
    fireEvent.click(
      await screen.findByRole('button', { name: ownedEntry.title })
    )
    expect(await screen.findByText('An old note')).toBeVisible()
    fireEvent.click(
      screen.getByRole('button', {
        name: 'deleteCommentConfirmTitle: Student',
      })
    )
    fireEvent.click(
      within(screen.getByRole('alertdialog')).getByRole('button', {
        name: 'deleteCommentConfirm',
      })
    )

    await waitFor(() => {
      expect(screen.queryByRole('alertdialog')).not.toBeInTheDocument()
      expect(screen.queryByText('An old note')).not.toBeInTheDocument()
    })
  })

  it('returns to the list when the entry was already deleted elsewhere', async () => {
    let initialListReturned = false
    mockApiFetch.mockImplementation(
      async (url: string, options?: RequestInit) => {
        if (url.startsWith('/api/feedback?')) {
          if (!initialListReturned) {
            initialListReturned = true
            return jsonResponse(ownedList)
          }
          return jsonResponse({ ...ownedList, items: [], total: 0 })
        }
        if (url === '/api/feedback/10/read') return jsonResponse({})
        if (url === '/api/feedback/10/comments')
          return jsonResponse({ items: [] })
        if (url === '/api/feedback/10' && options?.method === 'DELETE')
          return jsonResponse({}, 404)
        if (url === '/api/feedback/10') return jsonResponse({}, 404)
        return jsonResponse({}, 404)
      }
    )

    render(<FeedbackPage />)
    fireEvent.click(
      await screen.findByRole('button', { name: ownedEntry.title })
    )
    await screen.findByRole('heading', { name: ownedEntry.title })
    fireEvent.click(screen.getByRole('button', { name: deleteName }))
    fireEvent.click(
      within(screen.getByRole('alertdialog')).getByRole('button', {
        name: 'deleteEntryConfirm',
      })
    )

    await waitFor(() => {
      expect(screen.queryByRole('alertdialog')).not.toBeInTheDocument()
      expect(
        screen.queryByRole('heading', { name: ownedEntry.title })
      ).toBeNull()
    })
  })
})
