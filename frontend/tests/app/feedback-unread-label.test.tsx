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
import {
  FeedbackUnreadContext,
  refreshFeedbackUnread,
  useFeedbackUnread,
} from '@/components/feedback/unread'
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

function FeedbackWithSummary() {
  const sessionVersion = useAuthStore((s) => s.sessionVersion)
  const unread = useFeedbackUnread(true, sessionVersion)
  return (
    <FeedbackUnreadContext.Provider value={unread}>
      <output aria-label="total">{unread?.summary?.unread_count}</output>
      <FeedbackPage />
    </FeedbackUnreadContext.Provider>
  )
}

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

  it('marks a category across filters, preserving the other tab and its unread labels', async () => {
    const pending = Promise.withResolvers<Response>()
    const mark = vi.fn(() => pending.promise)
    let features = 12
    mockApiFetch.mockImplementation(async (url: string, init?: RequestInit) => {
      if (url === '/api/feedback/unread-summary') {
        return jsonResponse({
          unread_count: features + 2,
          unread_features: features,
          unread_bugs: 2,
        })
      }
      if (init?.method === 'POST') {
        expect(url).toBe('/api/feedback/read-all?type=feature')
        return mark()
      }
      if (url.includes('type=bug')) {
        return jsonResponse({
          items: [
            { ...ownedEntry, type: 'bug', title: 'Bug', unread_by_me: true },
          ],
          total: 1,
        })
      }
      return jsonResponse({ items: [], total: 0 })
    })
    render(<FeedbackWithSummary />)
    const button = screen.getByRole('button', { name: 'markFeaturesRead' })
    await waitFor(() => expect(button).toBeEnabled())
    expect(screen.getByText('noEntries')).toBeVisible()
    expect(
      screen.getByRole('button', { name: /tabFeatures/ })
    ).toHaveTextContent('12')
    expect(screen.getByLabelText('total')).toHaveTextContent('14')
    fireEvent.change(screen.getByRole('combobox'), {
      target: { value: 'done' },
    })
    await waitFor(() => expect(button).toBeEnabled())
    fireEvent.click(button)
    fireEvent.click(button)
    expect(button).toHaveAttribute('aria-busy', 'true')
    expect(mark).toHaveBeenCalledTimes(1)
    fireEvent.click(screen.getByRole('button', { name: /tabBugs/ }))
    expect(await screen.findByText('Bug')).toBeVisible()
    features = 0
    await act(async () => pending.resolve(new Response(null, { status: 204 })))
    expect(screen.getByLabelText('total')).toHaveTextContent('2')
    expect(screen.getByText('unread')).toBeVisible()
    expect(screen.getByRole('button', { name: 'markBugsRead' })).toBeEnabled()
    fireEvent.click(screen.getByRole('button', { name: 'tabFeatures' }))
    await screen.findByText('noEntries')
    expect(
      screen.getByRole('button', { name: 'markFeaturesRead' })
    ).toBeDisabled()
  })

  it('refreshes the current list when a bulk read finishes after leaving and returning', async () => {
    const pending = Promise.withResolvers<Response>()
    let read = false
    mockApiFetch.mockImplementation(async (url: string, init?: RequestInit) => {
      if (init?.method === 'POST') return pending.promise
      if (url.endsWith('/unread-summary')) {
        return jsonResponse({
          unread_count: read ? 0 : 1,
          unread_features: read ? 0 : 1,
          unread_bugs: 0,
        })
      }
      return jsonResponse({
        items: [{ ...ownedEntry, unread_by_me: !read }],
        total: 1,
      })
    })
    const first = render(<FeedbackWithSummary />)
    const button = screen.getByRole('button', { name: 'markFeaturesRead' })
    await waitFor(() => expect(button).toBeEnabled())
    fireEvent.click(button)
    first.unmount()
    render(<FeedbackWithSummary />)
    expect(await screen.findByText('unread')).toBeVisible()
    read = true
    await act(async () => pending.resolve(new Response(null, { status: 204 })))
    expect(screen.getByLabelText('total')).toHaveTextContent('0')
    expect(screen.queryByText('unread')).toBeNull()
    expect(screen.getByText(ownedEntry.title)).toBeVisible()
  })

  it('keeps unread activity on failure and clears it only after a successful retry', async () => {
    let read = false
    const posts: string[] = []
    mockApiFetch.mockImplementation(async (url: string, init?: RequestInit) => {
      if (url === '/api/feedback/unread-summary') {
        return jsonResponse({
          unread_count: read ? 0 : 1,
          unread_features: 0,
          unread_bugs: read ? 0 : 1,
        })
      }
      if (init?.method === 'POST') {
        posts.push(url)
        if (posts.length === 1) return jsonResponse({}, 503)
        read = true
        return new Response(null, { status: 204 })
      }
      return jsonResponse({
        items: url.includes('type=bug')
          ? [{ ...ownedEntry, type: 'bug', unread_by_me: !read }]
          : [],
        total: 1,
      })
    })
    render(<FeedbackWithSummary />)
    fireEvent.click(await screen.findByRole('button', { name: /tabBugs.*1/ }))
    const button = screen.getByRole('button', { name: 'markBugsRead' })
    await waitFor(() => expect(button).toBeEnabled())
    fireEvent.click(button)
    expect(await screen.findByRole('alert')).toHaveTextContent('errorMarkRead')
    expect(screen.getByText('unread')).toBeVisible()
    expect(screen.getByLabelText('total')).toHaveTextContent('1')
    fireEvent.click(button)
    await waitFor(() =>
      expect(screen.getByLabelText('total')).toHaveTextContent('0')
    )
    expect(screen.queryByText('unread')).toBeNull()
    expect(screen.queryByRole('alert')).toBeNull()
    expect(button).toBeDisabled()
    expect(posts).toEqual(Array(2).fill('/api/feedback/read-all?type=bug'))
  })

  it('recovers the shared counts and ignores a late summary from an earlier request', async () => {
    const pending = Promise.withResolvers<Response>()
    const summary = vi
      .fn()
      .mockReturnValueOnce(pending.promise)
      .mockResolvedValueOnce(jsonResponse({}, 503))
      .mockResolvedValueOnce(
        jsonResponse({ unread_count: 3, unread_features: 3, unread_bugs: 0 })
      )
    mockApiFetch.mockImplementation(async (url: string) =>
      url.endsWith('/unread-summary') ? summary() : jsonResponse(ownedList)
    )
    render(<FeedbackWithSummary />)
    await screen.findByText(ownedEntry.title)
    act(() => refreshFeedbackUnread())
    fireEvent.click(await screen.findByRole('button', { name: 'retry' }))
    await waitFor(() =>
      expect(screen.getByLabelText('total')).toHaveTextContent('3')
    )
    await act(async () =>
      pending.resolve(
        jsonResponse({ unread_count: 8, unread_features: 0, unread_bugs: 8 })
      )
    )
    expect(screen.getByLabelText('total')).toHaveTextContent('3')
    expect(
      screen.getByRole('button', { name: 'markFeaturesRead' })
    ).toBeEnabled()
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
