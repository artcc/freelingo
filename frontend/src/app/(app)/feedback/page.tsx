'use client'

import {
  useCallback,
  useContext,
  useEffect,
  useId,
  useMemo,
  useRef,
  useState,
} from 'react'
import { CheckCheck, LoaderCircle } from 'lucide-react'
import { useLocale, useTranslations } from 'next-intl'
import { apiFetch } from '@/lib/api'
import { useAuthStore } from '@/store/auth'
import { ConfirmDialog } from '@/components/ui/confirm-dialog'
import { Modal, ModalClose, ModalTitle } from '@/components/ui/modal'
import { PageLoading } from '@/components/ui/page-loading'
import { Pagination } from '@/components/ui/pagination'
import { AdminAuthorBadge } from '@/components/feedback/AdminAuthorBadge'
import {
  FeedbackUnreadContext,
  feedbackReadEvent,
  refreshFeedbackUnread,
} from '@/components/feedback/unread'

// ---------------------------------------------------------------------------
// Types
// ---------------------------------------------------------------------------

interface FeedbackAuthor {
  id: number
  username: string
  display_name: string
  role: 'admin' | 'user'
}

interface FeedbackEntry {
  id: number
  type: 'feature' | 'bug'
  title: string
  description: string
  status: string
  author: FeedbackAuthor
  vote_count: number
  voted_by_me: boolean
  unread_by_me: boolean
  comment_count: number
  created_at: string
}

interface FeedbackComment {
  id: number
  entry_id: number
  author: FeedbackAuthor
  body: string
  created_at: string
}

type Tab = 'feature' | 'bug'
type SortOption = 'votes' | 'date'

const PAGE_SIZE = 10

const STATUS_STYLES: Record<string, string> = {
  pending: 'border-fl-border text-fl-muted-2',
  planned: 'border-blue-500/40 text-blue-400',
  in_progress: 'border-yellow-500/40 text-yellow-400',
  done: 'border-green-500/40 text-green-400',
  declined: 'border-fl-error/30 text-fl-error-fg',
}

// ---------------------------------------------------------------------------
// Helpers
// ---------------------------------------------------------------------------

function formatDate(iso: string, locale: string): string {
  return new Date(iso).toLocaleDateString(locale, {
    year: 'numeric',
    month: 'short',
    day: 'numeric',
  })
}

// ---------------------------------------------------------------------------
// Sub-components
// ---------------------------------------------------------------------------

function StatusBadge({ status, label }: { status: string; label: string }) {
  const cls = STATUS_STYLES[status] ?? STATUS_STYLES.pending
  return (
    <span
      className={`text-fl-hint border px-2 py-0.5 font-mono tracking-widest uppercase ${cls}`}
    >
      {label}
    </span>
  )
}

// ---------------------------------------------------------------------------
// Create modal
// ---------------------------------------------------------------------------

interface CreateModalProps {
  type: Tab
  onClose: () => void
  onCreated: () => void
}

function CreateModal({ type, onClose, onCreated }: CreateModalProps) {
  const t = useTranslations('feedback')
  const tCommon = useTranslations('common')
  const formId = useId()
  const titleInput = useRef<HTMLInputElement>(null)
  const request = useRef<AbortController | null>(null)
  const [title, setTitle] = useState('')
  const [description, setDescription] = useState('')
  const [status, setStatus] = useState<
    'idle' | 'submitting' | 'rejected' | 'unknown'
  >('idle')
  const submitting = status === 'submitting'

  const inputCls =
    'w-full bg-fl-bg border border-fl-border px-4 py-3 font-mono text-xs text-fl-fg placeholder:text-fl-muted-4 focus:outline-none focus:border-fl-border-2 transition-colors resize-none'
  const textareaCls =
    'w-full bg-fl-bg border border-fl-border px-4 py-3 font-mono text-xs text-fl-fg placeholder:text-fl-muted-4 focus:outline-none focus:border-fl-border-2 transition-colors resize-y min-h-[106px]'

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault()
    if (request.current || status === 'unknown') return
    const controller = new AbortController()
    request.current = controller
    setStatus('submitting')
    try {
      const signal = AbortSignal.any([
        controller.signal,
        AbortSignal.timeout(20_000),
      ])
      const res = await apiFetch('/api/feedback', {
        method: 'POST',
        signal,
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          type,
          title: title.trim(),
          description: description.trim(),
        }),
      })
      signal.throwIfAborted()
      if (!res.ok) {
        setStatus(
          res.status === 408 || res.status >= 500 ? 'unknown' : 'rejected'
        )
        return
      }
    } catch {
      if (!controller.signal.aborted) setStatus('unknown')
      return
    } finally {
      request.current = null
    }
    setStatus('idle')
    onCreated()
  }

  useEffect(() => () => request.current?.abort(), [])

  return (
    <Modal
      open
      onClose={onClose}
      busy={submitting}
      size="form"
      initialFocus={titleInput}
    >
      <div className="border-fl-border flex shrink-0 items-center justify-between border-b px-6 py-4">
        <div className="flex items-center gap-2">
          <span aria-hidden="true" className="text-fl-label text-fl-muted-2">
            ●
          </span>
          <ModalTitle className="text-fl-label text-fl-muted-2 font-mono tracking-widest uppercase">
            {type === 'feature'
              ? t('modalCreateTitleFeature')
              : t('modalCreateTitleBug')}
          </ModalTitle>
        </div>
        <ModalClose
          disabled={submitting}
          aria-label={tCommon('close')}
          className="fl-btn-icon"
        >
          ✕
        </ModalClose>
      </div>
      <form onSubmit={handleSubmit} className="flex min-h-0 flex-col">
        <div className="fl-modal-body space-y-3 p-6">
          {(status === 'rejected' || status === 'unknown') && (
            <div
              role="alert"
              className="border-fl-error/40 text-fl-error border px-4 py-3 font-mono text-xs"
            >
              {status === 'unknown'
                ? tCommon('submissionUnknown')
                : t('errorSubmit')}
            </div>
          )}
          <div>
            <label
              htmlFor={`${formId}-title`}
              className="text-fl-muted-2 mb-1 block font-mono text-xs tracking-widest uppercase"
            >
              {t('labelTitle')}
            </label>
            <input
              id={`${formId}-title`}
              ref={titleInput}
              type="text"
              required
              disabled={submitting}
              readOnly={status === 'unknown'}
              maxLength={200}
              value={title}
              onChange={(e) => setTitle(e.target.value)}
              placeholder={
                type === 'feature'
                  ? t('placeholderTitleFeature')
                  : t('placeholderTitleBug')
              }
              className={inputCls}
            />
          </div>
          <div>
            <label
              htmlFor={`${formId}-description`}
              className="text-fl-muted-2 mb-1 block font-mono text-xs tracking-widest uppercase"
            >
              {t('labelDescription')}
            </label>
            <textarea
              id={`${formId}-description`}
              required
              disabled={submitting}
              readOnly={status === 'unknown'}
              maxLength={5000}
              rows={5}
              value={description}
              onChange={(e) => setDescription(e.target.value)}
              placeholder={
                type === 'feature'
                  ? t('placeholderDescriptionFeature')
                  : t('placeholderDescriptionBug')
              }
              className={textareaCls}
            />
          </div>
        </div>
        <div className="flex shrink-0 gap-2 px-6 pb-6">
          <ModalClose disabled={submitting} className="fl-btn-secondary flex-1">
            {status === 'unknown' ? tCommon('close') : t('cancel')}
          </ModalClose>
          {status !== 'unknown' && (
            <button
              type="submit"
              disabled={submitting}
              aria-busy={submitting}
              className="fl-btn-primary flex-1"
            >
              {submitting ? t('submitting') : t('submit')}
            </button>
          )}
        </div>
      </form>
    </Modal>
  )
}

// ---------------------------------------------------------------------------
// Detail view
// ---------------------------------------------------------------------------

interface DetailViewProps {
  entry: FeedbackEntry
  currentUserId: number | undefined
  isAdmin: boolean
  getStatusLabel: (status: string) => string
  onBack: () => void
  onVoteToggled: (entryId: number, voted: boolean, voteCount: number) => void
  onEntryRead: (entryId: number) => void
  onEntryDeleted: (entryId: number) => void
}

function DetailView({
  entry: initialEntry,
  currentUserId,
  isAdmin,
  getStatusLabel,
  onBack,
  onVoteToggled,
  onEntryRead,
  onEntryDeleted,
}: DetailViewProps) {
  const t = useTranslations('feedback')
  const locale = useLocale()
  const [entry, setEntry] = useState(initialEntry)
  const [comments, setComments] = useState<FeedbackComment[]>([])
  const [commentBody, setCommentBody] = useState('')
  const [postingComment, setPostingComment] = useState(false)
  const [deletePendingComment, setDeletePendingComment] =
    useState<FeedbackComment | null>(null)
  const [deleteEntryPending, setDeleteEntryPending] = useState(false)
  const [deleting, setDeleting] = useState(false)
  const [deleteError, setDeleteError] = useState('')
  const [voting, setVoting] = useState(false)
  const [error, setError] = useState('')

  // Load comments on mount
  useEffect(() => {
    apiFetch(`/api/feedback/${entry.id}/read`, { method: 'POST' })
      .then((r) => {
        if (r.ok) {
          onEntryRead(entry.id)
          refreshFeedbackUnread()
        }
      })
      .catch(() => {})

    apiFetch(`/api/feedback/${entry.id}/comments`)
      .then((r) => r.json())
      .then((d) => setComments(d.items ?? []))
      .catch(() => {})
  }, [entry.id, onEntryRead])

  async function handleVote() {
    if (voting) return
    setVoting(true)
    try {
      const res = await apiFetch(`/api/feedback/${entry.id}/vote`, {
        method: 'POST',
      })
      if (res.ok) {
        const data = await res.json()
        setEntry((e) => ({
          ...e,
          voted_by_me: data.voted,
          vote_count: data.vote_count,
        }))
        onVoteToggled(entry.id, data.voted, data.vote_count)
      }
    } finally {
      setVoting(false)
    }
  }

  async function handlePostComment(e: React.FormEvent) {
    e.preventDefault()
    if (!commentBody.trim()) return
    setPostingComment(true)
    setError('')
    try {
      const res = await apiFetch(`/api/feedback/${entry.id}/comments`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ body: commentBody.trim() }),
      })
      if (!res.ok) throw new Error()
      const comment: FeedbackComment = await res.json()
      setComments((prev) => [...prev, comment])
      setEntry((e) => ({ ...e, comment_count: e.comment_count + 1 }))
      setCommentBody('')
      onEntryRead(entry.id)
      refreshFeedbackUnread()
    } catch {
      setError(t('errorSubmit'))
    } finally {
      setPostingComment(false)
    }
  }

  async function confirmDelete() {
    if (deleting || (!deletePendingComment && !deleteEntryPending)) return
    const commentId = deletePendingComment?.id
    const url = `/api/feedback/${entry.id}`
    setDeleting(true)
    setDeleteError('')
    try {
      const res = await apiFetch(
        commentId !== undefined ? `${url}/comments/${commentId}` : url,
        { method: 'DELETE' }
      )
      if (res.status === 404) {
        const current = await apiFetch(url)
        if (current.status === 404) {
          setDeleteEntryPending(false)
          setDeletePendingComment(null)
          onEntryDeleted(entry.id)
          onBack()
          return
        }
        if (!current.ok) throw new Error()
        const latest = (await current.json()) as FeedbackEntry & {
          comments: FeedbackComment[]
        }
        if (
          commentId !== undefined &&
          !latest.comments.some((comment) => comment.id === commentId)
        ) {
          setEntry(latest)
          setComments(latest.comments)
          setDeletePendingComment(null)
          return
        }
        throw new Error()
      }
      if (!res.ok) throw new Error()
      if (commentId !== undefined) {
        setComments((prev) => prev.filter((c) => c.id !== commentId))
        setEntry((e) => ({
          ...e,
          comment_count: Math.max(0, e.comment_count - 1),
        }))
        setDeletePendingComment(null)
      } else {
        setDeleteEntryPending(false)
        onEntryDeleted(entry.id)
        onBack()
      }
    } catch {
      setDeleteError(t('errorSubmit'))
    } finally {
      setDeleting(false)
    }
  }

  const statusLabel = getStatusLabel(entry.status)

  return (
    <div className="space-y-4">
      {/* Back */}
      <button onClick={onBack} className="fl-btn-text">
        {t('backToList')}
      </button>

      {/* Entry card */}
      <div className="border-fl-border bg-fl-surface border">
        <div className="border-fl-border space-y-3 border-b px-6 py-5">
          <div className="flex flex-wrap items-start justify-between gap-3">
            <h2 className="text-fl-fg min-w-0 flex-1 font-mono text-base leading-snug font-bold">
              {entry.title}
            </h2>
            <StatusBadge status={entry.status} label={statusLabel} />
          </div>
          <p className="text-fl-muted-1 font-mono text-xs leading-relaxed whitespace-pre-wrap">
            {entry.description}
          </p>
          <div className="flex flex-wrap items-center gap-3 pt-1">
            <span className="text-fl-label text-fl-muted-4 inline-flex flex-wrap items-center gap-x-1 font-mono">
              <span>
                {t('by')} {entry.author.display_name}
              </span>
              <AdminAuthorBadge role={entry.author.role} />
              <span>· {formatDate(entry.created_at, locale)}</span>
            </span>
            {/* Vote button — only for features */}
            {entry.type === 'feature' && (
              <button
                onClick={handleVote}
                disabled={voting}
                aria-pressed={entry.voted_by_me}
                aria-busy={voting}
                aria-label={t(
                  entry.voted_by_me ? 'removeVoteAction' : 'voteAction'
                )}
                aria-describedby="feedback-detail-votes"
                className="fl-btn-secondary fl-btn-compact"
              >
                <span aria-hidden="true">{entry.voted_by_me ? '✓' : '▲'}</span>
                <span id="feedback-detail-votes">
                  {entry.vote_count === 1
                    ? t('vote')
                    : t('votes', { count: entry.vote_count })}
                </span>
              </button>
            )}
            {/* Delete — author or admin */}
            {(currentUserId === entry.author.id || isAdmin) && (
              <button
                onClick={() => {
                  setDeleteError('')
                  setDeleteEntryPending(true)
                }}
                aria-label={`${t('deleteEntryConfirmTitle')}: ${entry.title}`}
                className="fl-btn-danger-outline fl-btn-compact ml-auto"
              >
                {t('deleteEntry')}
              </button>
            )}
          </div>
        </div>

        {/* Comments */}
        <div className="divide-fl-border divide-y">
          {comments.length === 0 ? (
            <p className="text-fl-muted-4 px-6 py-6 text-center font-mono text-xs">
              {t('addComment')}
            </p>
          ) : (
            comments.map((c) => (
              <div key={c.id} className="space-y-1 px-6 py-4">
                <div className="flex items-center justify-between gap-2">
                  <span className="text-fl-label text-fl-muted-2 inline-flex flex-wrap items-center gap-x-1 font-mono">
                    <span>{c.author.display_name}</span>
                    <AdminAuthorBadge role={c.author.role} />
                    <span>· {formatDate(c.created_at, locale)}</span>
                  </span>
                  {currentUserId === c.author.id && (
                    <button
                      onClick={() => {
                        setDeleteError('')
                        setDeletePendingComment(c)
                      }}
                      aria-label={`${t('deleteCommentConfirmTitle')}: ${c.author.display_name}`}
                      aria-describedby={`feedback-comment-${c.id}`}
                      className="fl-btn-danger-outline fl-btn-compact"
                    >
                      {t('deleteComment')}
                    </button>
                  )}
                </div>
                <p
                  id={`feedback-comment-${c.id}`}
                  className="text-fl-muted-1 font-mono text-xs leading-relaxed whitespace-pre-wrap"
                >
                  {c.body}
                </p>
              </div>
            ))
          )}
        </div>

        {/* Add comment form */}
        <form
          onSubmit={handlePostComment}
          className="border-fl-border space-y-2 border-t px-6 py-4"
        >
          {error && (
            <div className="border-fl-error/40 text-fl-error border px-4 py-2 font-mono text-xs">
              ✕ {error}
            </div>
          )}
          <textarea
            rows={2}
            value={commentBody}
            onChange={(e) => setCommentBody(e.target.value)}
            placeholder={t('commentPlaceholder')}
            maxLength={2000}
            className="bg-fl-bg border-fl-border text-fl-fg placeholder:text-fl-muted-4 focus:border-fl-border-2 min-h-[50px] w-full resize-y border px-4 py-2 font-mono text-xs transition-colors focus:outline-none"
          />
          <button
            type="submit"
            disabled={postingComment || !commentBody.trim()}
            aria-busy={postingComment}
            className="fl-btn-primary"
          >
            {postingComment ? t('postingComment') : t('postComment')}
          </button>
        </form>
      </div>

      {/* Confirm deletion */}
      <ConfirmDialog
        open={deleteEntryPending || deletePendingComment !== null}
        title={t(
          deletePendingComment
            ? 'deleteCommentConfirmTitle'
            : 'deleteEntryConfirmTitle'
        )}
        message={t(
          deletePendingComment
            ? 'deleteCommentConfirmMessage'
            : 'deleteEntryConfirmMessage'
        )}
        confirmLabel={t(
          deletePendingComment ? 'deleteCommentConfirm' : 'deleteEntryConfirm'
        )}
        danger
        confirming={deleting}
        error={deleteError}
        onConfirm={confirmDelete}
        onCancel={() => {
          setDeleteEntryPending(false)
          setDeletePendingComment(null)
        }}
      />
    </div>
  )
}

// ---------------------------------------------------------------------------
// Main page
// ---------------------------------------------------------------------------

export default function FeedbackPage() {
  const sessionVersion = useAuthStore((s) => s.sessionVersion)
  return <FeedbackContent key={sessionVersion} />
}

function FeedbackContent() {
  const t = useTranslations('feedback')
  const tCommon = useTranslations('common')
  const tAdmin = useTranslations('admin')
  const locale = useLocale()
  const currentUserId = useAuthStore((s) => s.user?.id)
  const isAdmin = useAuthStore((s) => s.user?.role === 'admin')

  const [tab, setTab] = useState<Tab>('feature')
  const unread = useContext(FeedbackUnreadContext)
  const counts = {
    feature: unread?.summary?.unread_features ?? 0,
    bug: unread?.summary?.unread_bugs ?? 0,
  }
  const [marking, setMarking] = useState<Tab | null>(null)
  const [markError, setMarkError] = useState<Tab | null>(null)
  const [sort, setSort] = useState<SortOption>('votes')
  const [statusFilter, setStatusFilter] = useState<string>('')
  const [entries, setEntries] = useState<FeedbackEntry[]>([])
  const [total, setTotal] = useState(0)
  const [page, setPage] = useState(0)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [showCreate, setShowCreate] = useState(false)
  const loadController = useRef<AbortController | null>(null)
  const listContext = useRef('')
  const [votingId, setVotingId] = useState<number | null>(null)
  const [deletingId, setDeletingId] = useState<number | null>(null)
  const [reload, setReload] = useState(0)

  // Detail view
  const [selectedEntry, setSelectedEntry] = useState<FeedbackEntry | null>(null)

  // Delete confirm (from list)
  const [deletePending, setDeletePending] = useState<FeedbackEntry | null>(null)
  const [deleteError, setDeleteError] = useState('')

  const loadEntries = useCallback(
    async (
      pageIndex: number,
      currentTab: Tab,
      currentSort: SortOption,
      currentStatus: string,
      refreshSummary = true
    ) => {
      loadController.current?.abort()
      const controller = new AbortController()
      loadController.current = controller
      const signal = AbortSignal.any([
        controller.signal,
        AbortSignal.timeout(20_000),
      ])
      const context = JSON.stringify([
        pageIndex,
        currentTab,
        currentSort,
        currentStatus,
      ])
      if (listContext.current !== context) {
        setEntries([])
        setTotal(0)
        listContext.current = context
      }
      setLoading(true)
      setError('')
      if (refreshSummary) refreshFeedbackUnread()
      try {
        const params = new URLSearchParams({
          type: currentTab,
          sort: currentSort,
          order: 'desc',
          skip: String(pageIndex * PAGE_SIZE),
          limit: String(PAGE_SIZE),
        })
        if (currentStatus) params.set('status', currentStatus)
        const res = await apiFetch(`/api/feedback?${params.toString()}`, {
          signal,
        })
        if (!res.ok) throw new Error()
        const data = await res.json()
        signal.throwIfAborted()
        if (loadController.current !== controller) return
        setEntries(data.items)
        setTotal(data.total)
      } catch {
        if (loadController.current === controller) setError(t('errorLoad'))
      } finally {
        if (loadController.current === controller) setLoading(false)
      }
    },
    [t]
  )

  useEffect(() => {
    loadEntries(page, tab, sort, statusFilter)
    // The user can leave and return while a bulk read is still in flight.
    function onBulkRead(event: Event) {
      if (event instanceof CustomEvent && event.detail === tab) {
        loadEntries(page, tab, sort, statusFilter, false)
      }
    }
    window.addEventListener(feedbackReadEvent, onBulkRead)
    return () => {
      window.removeEventListener(feedbackReadEvent, onBulkRead)
      loadController.current?.abort()
      loadController.current = null
    }
  }, [loadEntries, page, tab, sort, statusFilter, reload])

  function handleVoteToggled(
    entryId: number,
    voted: boolean,
    voteCount: number
  ) {
    setEntries((prev) =>
      prev.map((e) =>
        e.id === entryId
          ? { ...e, voted_by_me: voted, vote_count: voteCount }
          : e
      )
    )
  }

  const handleEntryRead = useCallback((entryId: number) => {
    setEntries((prev) =>
      prev.map((e) => (e.id === entryId ? { ...e, unread_by_me: false } : e))
    )
    setSelectedEntry((entry) =>
      entry?.id === entryId ? { ...entry, unread_by_me: false } : entry
    )
  }, [])

  async function markAllRead() {
    if (marking || !counts[tab] || unread?.status !== 'ready') return
    const owner = loadController.current
    const sessionVersion = useAuthStore.getState().sessionVersion
    setMarking(tab)
    setMarkError(null)
    try {
      const res = await apiFetch(`/api/feedback/read-all?type=${tab}`, {
        method: 'POST',
        signal: AbortSignal.timeout(20_000),
      })
      if (!res.ok) throw new Error()
      if (useAuthStore.getState().sessionVersion !== sessionVersion) return
      if (owner === loadController.current) {
        setEntries((prev) =>
          prev.map((entry) => ({ ...entry, unread_by_me: false }))
        )
      }
      window.dispatchEvent(new CustomEvent(feedbackReadEvent, { detail: tab }))
    } catch {
      setMarkError(tab)
    } finally {
      setMarking(null)
    }
  }

  function handleEntryDeleted(entryId: number) {
    if (!loadController.current) return
    const newTotal = total - 1
    setTotal(newTotal)
    setEntries((prev) => prev.filter((e) => e.id !== entryId))
    const maxPage = Math.max(0, Math.ceil(newTotal / PAGE_SIZE) - 1)
    const targetPage = Math.min(page, maxPage)
    if (targetPage !== page) {
      setPage(targetPage)
    } else {
      loadEntries(targetPage, tab, sort, statusFilter)
    }
  }

  async function handleDeleteFromList(entry: FeedbackEntry) {
    if (deletingId !== null || loading) return
    const owner = loadController.current
    setDeletingId(entry.id)
    setDeleteError('')
    try {
      const res = await apiFetch(`/api/feedback/${entry.id}`, {
        method: 'DELETE',
      })
      if (!res.ok) throw new Error()
      if (!loadController.current) return
      setDeletePending(null)
      if (loadController.current === owner) handleEntryDeleted(entry.id)
      else setReload((value) => value + 1)
    } catch {
      if (loadController.current) setDeleteError(tAdmin('feedbackDeleteError'))
    } finally {
      if (loadController.current) setDeletingId(null)
    }
  }

  const statusOptions = useMemo(
    () => [
      { value: '', label: t('filterAll') },
      ...[
        { value: 'pending', label: t('statusPending') },
        { value: 'planned', label: t('statusPlanned') },
        { value: 'in_progress', label: t('statusInProgress') },
        { value: 'done', label: t('statusDone') },
        { value: 'declined', label: t('statusDeclined') },
      ].sort((a, b) => a.label.localeCompare(b.label)),
    ],
    [t]
  )

  function getStatusLabel(status: string) {
    return statusOptions.find((o) => o.value === status)?.label ?? status
  }

  // If a detail view is open, render it instead
  if (selectedEntry) {
    return (
      <div className="mx-auto max-w-4xl p-6">
        <DetailView
          entry={selectedEntry}
          currentUserId={currentUserId}
          isAdmin={isAdmin}
          getStatusLabel={getStatusLabel}
          onBack={() => setSelectedEntry(null)}
          onVoteToggled={handleVoteToggled}
          onEntryRead={handleEntryRead}
          onEntryDeleted={handleEntryDeleted}
        />
      </div>
    )
  }

  return (
    <div className="mx-auto max-w-4xl space-y-4 p-6">
      {/* Page header */}
      <div className="border-fl-border border-b pb-4">
        <p className="text-fl-label text-fl-muted-2 mb-1 font-mono tracking-widest uppercase">
          {t('title')}
        </p>
        <h1 className="text-fl-fg font-mono text-2xl font-bold tracking-tight">
          {t('subtitle')}
        </h1>
      </div>

      {/* Tabs */}
      <div className="border-fl-border flex flex-wrap items-center gap-y-2 border-b">
        {(['feature', 'bug'] as Tab[]).map((tabOption) => (
          <button
            key={tabOption}
            aria-pressed={tab === tabOption}
            onClick={() => {
              setPage(0)
              setTab(tabOption)
              setMarkError(null)
            }}
            className={`-mb-px min-h-11 border-b-2 px-4 py-2 text-sm font-semibold transition-colors ${
              tab === tabOption
                ? 'border-fl-fg text-fl-fg'
                : 'text-fl-muted-2 hover:text-fl-fg border-transparent'
            }`}
          >
            {tabOption === 'feature' ? t('tabFeatures') : t('tabBugs')}
            {counts[tabOption] > 0 && (
              <span className="text-fl-label ml-2 inline-flex min-h-6 min-w-6 items-center justify-center rounded-full bg-red-600 px-1 font-bold text-white">
                <span className="sr-only">{t('unread')}: </span>
                {counts[tabOption]}
              </span>
            )}
          </button>
        ))}
        <div className="ml-auto flex w-full flex-wrap items-center justify-end gap-2 sm:w-auto">
          <button
            type="button"
            className="fl-btn-text fl-btn-compact"
            onClick={markAllRead}
            disabled={
              loading || !!marking || unread?.status !== 'ready' || !counts[tab]
            }
            aria-busy={marking === tab}
          >
            {marking === tab ? (
              <LoaderCircle
                size={18}
                aria-hidden="true"
                className="motion-safe:animate-spin"
              />
            ) : (
              <CheckCheck size={18} aria-hidden="true" />
            )}
            {tab === 'feature' ? t('markFeaturesRead') : t('markBugsRead')}
          </button>
          <button
            onClick={() => setShowCreate(true)}
            className="fl-btn-secondary fl-btn-compact"
          >
            {tab === 'feature' ? t('newFeature') : t('newBug')}
          </button>
        </div>
      </div>
      {markError === tab && (
        <p role="alert" className="text-fl-error-fg text-sm">
          {t('errorMarkRead')}
        </p>
      )}
      {unread?.status === 'error' && (
        <div role="alert" className="text-fl-error-fg text-sm">
          {t('errorLoad')}
          <button
            className="fl-btn-text fl-btn-compact ml-3"
            onClick={refreshFeedbackUnread}
          >
            {tCommon('retry')}
          </button>
        </div>
      )}

      {/* Filters + sort row */}
      <div className="flex flex-wrap items-center gap-3">
        <span className="text-fl-muted-4 font-mono text-xs tracking-widest uppercase">
          {t('sortBy')}
        </span>
        {(['votes', 'date'] as SortOption[]).map((s) => (
          <button
            key={s}
            aria-pressed={sort === s}
            onClick={() => {
              setPage(0)
              setSort(s)
            }}
            className="fl-btn-secondary fl-btn-compact"
          >
            {sort === s && <span aria-hidden="true">✓</span>}
            {s === 'votes' ? t('sortVotes') : t('sortDate')}
          </button>
        ))}

        <span className="text-fl-muted-4 ml-2 font-mono text-xs tracking-widest uppercase">
          {t('filterStatus')}
        </span>
        <select
          aria-label={t('filterStatus')}
          value={statusFilter}
          onChange={(e) => {
            setPage(0)
            setStatusFilter(e.target.value)
          }}
          className="bg-fl-bg border-fl-border text-fl-muted-1 focus:border-fl-border-2 appearance-none border px-3 py-1 font-mono text-xs transition-colors focus:outline-none"
        >
          {statusOptions.map((o) => (
            <option key={o.value} value={o.value}>
              {o.label}
            </option>
          ))}
        </select>
      </div>

      {/* Error */}
      {error && (
        <div className="border-fl-error/40 text-fl-error border px-4 py-3 font-mono text-xs">
          ✕ {error}
          <button
            onClick={() => loadEntries(page, tab, sort, statusFilter)}
            disabled={loading}
            className="fl-btn-text fl-btn-compact ml-3"
          >
            {tCommon('retry')}
          </button>
        </div>
      )}

      {/* List */}
      <div className="border-fl-border bg-fl-surface border">
        {loading && (
          <PageLoading
            fullScreen={false}
            className="block px-6 py-10 text-center"
          />
        )}
        {entries.length === 0 ? (
          !loading &&
          !error && (
            <p className="text-fl-muted-2 px-6 py-10 text-center font-mono text-xs">
              {t('noEntries')}
            </p>
          )
        ) : (
          <div>
            {entries.map((entry, i) => {
              const canDelete = currentUserId === entry.author.id || isAdmin
              const voteLabel = t(
                entry.voted_by_me ? 'removeVoteAction' : 'voteAction'
              )
              return (
                <div
                  key={entry.id}
                  className={`flex gap-4 px-5 py-4 ${
                    i < entries.length - 1 ? 'border-fl-border border-b' : ''
                  }`}
                >
                  {/* Vote column — only for features */}
                  {entry.type === 'feature' && (
                    <div className="flex shrink-0 flex-col items-center gap-0.5 pt-0.5">
                      <button
                        disabled={loading || votingId !== null}
                        onClick={async () => {
                          if (loading || votingId !== null) return
                          const owner = loadController.current
                          const sessionVersion =
                            useAuthStore.getState().sessionVersion
                          setVotingId(entry.id)
                          try {
                            const res = await apiFetch(
                              `/api/feedback/${entry.id}/vote`,
                              { method: 'POST' }
                            )
                            if (!res.ok) throw new Error()
                            const data = await res.json()
                            if (
                              useAuthStore.getState().sessionVersion !==
                              sessionVersion
                            ) {
                              return
                            }
                            if (loadController.current !== owner) {
                              if (loadController.current) {
                                setReload((value) => value + 1)
                              }
                              return
                            }
                            handleVoteToggled(
                              entry.id,
                              data.voted,
                              data.vote_count
                            )
                          } catch {
                            if (loadController.current === owner) {
                              setError(t('errorSubmit'))
                            }
                          } finally {
                            if (loadController.current) setVotingId(null)
                          }
                        }}
                        className="fl-btn-secondary fl-btn-compact"
                        title={voteLabel}
                        aria-label={voteLabel}
                        aria-describedby={`feedback-title-${entry.id}`}
                        aria-pressed={entry.voted_by_me}
                        aria-busy={votingId === entry.id}
                      >
                        {entry.voted_by_me ? '✓' : '▲'}
                      </button>
                      <span className="text-fl-label text-fl-muted-2 font-mono tabular-nums">
                        {entry.vote_count}
                      </span>
                    </div>
                  )}
                  {/* Bug entries — show placeholder column for alignment */}
                  {entry.type === 'bug' && <div className="w-8 shrink-0" />}

                  {/* Content */}
                  <div className="min-w-0 flex-1 space-y-1.5">
                    <div className="flex flex-wrap items-center gap-2">
                      <button
                        id={`feedback-title-${entry.id}`}
                        type="button"
                        onClick={() => setSelectedEntry(entry)}
                        className="text-fl-fg min-h-11 max-w-full grow text-left text-sm font-semibold wrap-anywhere underline underline-offset-4"
                      >
                        {entry.title}
                      </button>
                      <StatusBadge
                        status={entry.status}
                        label={getStatusLabel(entry.status)}
                      />
                      {entry.unread_by_me && (
                        <span className="text-fl-label border border-red-500/40 px-2 py-0.5 font-mono leading-none font-bold tracking-widest text-red-400 uppercase">
                          {t('unread')}
                        </span>
                      )}
                    </div>
                    <p className="text-fl-muted-2 line-clamp-2 font-mono text-xs leading-relaxed">
                      {entry.description}
                    </p>
                    <div className="flex flex-wrap items-center gap-3">
                      <span className="text-fl-label text-fl-muted-4 inline-flex flex-wrap items-center gap-x-1 font-mono">
                        <span>
                          {t('by')} {entry.author.display_name}
                        </span>
                        <AdminAuthorBadge role={entry.author.role} />
                        <span>· {formatDate(entry.created_at, locale)}</span>
                      </span>
                      {entry.comment_count > 0 && (
                        <span className="text-fl-label text-fl-muted-4 font-mono">
                          ◌{' '}
                          {entry.comment_count === 1
                            ? t('comment')
                            : t('comments', { count: entry.comment_count })}
                        </span>
                      )}
                      {canDelete && (
                        <button
                          disabled={loading || deletingId !== null}
                          onClick={() => {
                            setDeleteError('')
                            setDeletePending(entry)
                          }}
                          aria-label={`${t('deleteEntryConfirmTitle')}: ${entry.title}`}
                          className="fl-btn-danger-outline fl-btn-compact ml-auto"
                        >
                          {t('deleteEntry')}
                        </button>
                      )}
                    </div>
                  </div>
                </div>
              )
            })}
          </div>
        )}
      </div>

      {/* Pagination */}
      <Pagination
        page={page}
        totalPages={Math.ceil(total / PAGE_SIZE)}
        onPageChange={setPage}
        prevLabel={t('prevPage')}
        nextLabel={t('nextPage')}
      />

      {/* Create modal */}
      {showCreate && (
        <CreateModal
          type={tab}
          onClose={() => setShowCreate(false)}
          onCreated={() => {
            if (!loadController.current) return
            setShowCreate(false)
            setPage(0)
            setReload((value) => value + 1)
          }}
        />
      )}

      {/* Confirm delete from list */}
      <ConfirmDialog
        open={deletePending !== null}
        title={t('deleteEntryConfirmTitle')}
        message={t('deleteEntryConfirmMessage')}
        confirmLabel={t('deleteEntryConfirm')}
        danger
        confirming={deletingId !== null}
        error={deleteError}
        onConfirm={() => deletePending && handleDeleteFromList(deletePending)}
        onCancel={() => {
          setDeleteError('')
          setDeletePending(null)
        }}
      />
    </div>
  )
}
