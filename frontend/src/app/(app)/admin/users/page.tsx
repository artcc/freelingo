'use client'

import { useCallback, useEffect, useMemo, useRef, useState } from 'react'
import { useSearchParams } from 'next/navigation'
import Link from 'next/link'
import { useLocale, useTranslations } from 'next-intl'
import {
  ChartColumn,
  Check,
  Clipboard,
  CreditCard,
  FilterX,
  LinkIcon,
  Loader2,
  Plus,
  Search,
  Trash2,
  UserCheck,
  UserMinus,
  Users,
  X,
  UserPlus,
} from 'lucide-react'
import { AdminNav } from '@/components/admin/AdminNav'
import { AdminMetric, AdminPageHeader } from '@/components/admin/AdminShell'
import { ConfirmDialog } from '@/components/ui/confirm-dialog'
import { PageLoading } from '@/components/ui/page-loading'
import { Pagination } from '@/components/ui/pagination'
import { apiFetch } from '@/lib/api'
import { NATIVE_LANGUAGES } from '@/lib/locales'
import {
  DEFAULT_TARGET_LANGUAGE,
  TARGET_LANGUAGE_CATALOG,
  SUPPORTED_TARGET_LANGUAGES,
} from '@/lib/target-languages'
import { useAuthStore } from '@/store/auth'
import { useConfigStore } from '@/store/config'
import { useLanguageStore } from '@/store/language'

interface AdminUserItem {
  id: number
  username: string
  email: string | null
  display_name: string
  role: string
  native_language: string
  is_active: boolean
  subscription_status: string
}

const PAGE_SIZE = 10

interface UserMetrics {
  users_active: number
  subscriptions_active: number
  users_total: number
}

function statusBadgeClass(status: string) {
  switch (status) {
    case 'active':
      return 'border-green-500/40 text-green-400'
    case 'trialing':
      return 'border-blue-500/40 text-blue-400'
    case 'past_due':
    case 'unpaid':
    case 'paused':
      return 'border-yellow-500/40 text-yellow-400'
    case 'incomplete':
    case 'incomplete_expired':
      return 'border-orange-500/40 text-orange-400'
    case 'canceled':
      return 'border-fl-border text-fl-muted-2'
    default:
      return 'border-fl-border text-fl-muted-3'
  }
}

export default function AdminUsersPage() {
  const locale = useLocale()
  const t = useTranslations('admin')
  const tCommon = useTranslations('common')
  const tRegister = useTranslations('auth.register')
  const tBilling = useTranslations('billing')
  const tLang = useTranslations('languages')
  const tTarget = useTranslations('targetLanguages')
  const tDeletion = useTranslations('accountDeletion')
  const searchParams = useSearchParams()
  const [users, setUsers] = useState<AdminUserItem[]>([])
  const [total, setTotal] = useState(0)
  const [metrics, setMetrics] = useState<UserMetrics | null>(null)
  const [metricsFailed, setMetricsFailed] = useState(false)
  const [metricsRevision, setMetricsRevision] = useState(0)
  const [page, setPage] = useState(0)
  const [searchInput, setSearchInput] = useState(
    () => searchParams.get('q') ?? ''
  )
  const [searchTerm, setSearchTerm] = useState(
    () => searchParams.get('q') ?? ''
  )
  const [subscriptionFilter, setSubscriptionFilter] = useState(() => {
    const subscription = searchParams.get('subscription')
    return subscription &&
      [
        'none',
        'trialing',
        'active',
        'past_due',
        'canceled',
        'incomplete',
        'incomplete_expired',
        'unpaid',
        'paused',
      ].includes(subscription)
      ? subscription
      : ''
  })
  const [roleFilter, setRoleFilter] = useState(() => {
    const role = searchParams.get('role')
    return role === 'user' || role === 'admin' ? role : ''
  })
  const [activeFilter, setActiveFilter] = useState(() => {
    const active = searchParams.get('is_active')
    return active === 'true' || active === 'false' ? active : ''
  })
  const [listState, setListState] = useState<'initial' | 'loading' | 'idle'>(
    'initial'
  )
  const loading = listState !== 'idle'
  const [showCreate, setShowCreate] = useState(false)
  const createTrigger = useRef<HTMLButtonElement>(null)
  const createTitle = useRef<HTMLHeadingElement>(null)
  const [inviteUrl, setInviteUrl] = useState('')
  const [inviteCopied, setInviteCopied] = useState(false)
  const [form, setForm] = useState({
    username: '',
    email: '',
    password: '',
    display_name: '',
    native_language: 'es',
    target_language: DEFAULT_TARGET_LANGUAGE,
    role: 'user',
  })
  const [error, setError] = useState('')
  const [createSaving, setCreateSaving] = useState(false)
  const [actionBusy, setActionBusy] = useState<string | null>(null)
  const [deletePending, setDeletePending] = useState<AdminUserItem | null>(null)
  const [deleteError, setDeleteError] = useState('')
  const deleteRequest = useRef<AbortController | null>(null)
  const [activePending, setActivePending] = useState<AdminUserItem | null>(null)
  const loadRequestId = useRef(0)
  const currentUserId = useAuthStore((s) => s.user?.id)
  const isAdmin = useAuthStore((s) => s.user?.role === 'admin')
  const sessionVersion = useAuthStore((s) => s.sessionVersion)
  const stripeEnabled = useConfigStore((s) => s.stripeEnabled)
  const availableLanguageCodes = useLanguageStore(
    (s) => s.availableLanguageCodes
  )

  useEffect(() => {
    if (!isAdmin) return
    const controller = new AbortController()
    async function loadMetrics() {
      try {
        const response = await apiFetch('/api/admin/stats', {
          signal: controller.signal,
          cache: 'no-store',
        })
        if (!response.ok) throw new Error()
        const data: UserMetrics = await response.json()
        if (!controller.signal.aborted) {
          setMetrics(data)
          setMetricsFailed(false)
        }
      } catch {
        if (!controller.signal.aborted) {
          setMetrics(null)
          setMetricsFailed(true)
        }
      }
    }
    void loadMetrics()
    return () => controller.abort()
  }, [isAdmin, currentUserId, sessionVersion, metricsRevision])

  function refreshMetrics() {
    setMetricsFailed(false)
    setMetricsRevision((revision) => revision + 1)
  }

  useEffect(() => {
    function cancelRequests() {
      ++loadRequestId.current
      deleteRequest.current?.abort()
      deleteRequest.current = null
    }
    const unsubscribe = useAuthStore.subscribe((state, previous) => {
      if (
        state.sessionVersion !== previous.sessionVersion ||
        state.user?.id !== previous.user?.id
      ) {
        cancelRequests()
        setMetrics(null)
        setMetricsFailed(false)
        setActionBusy(null)
        setDeletePending(null)
        setDeleteError('')
      }
    })
    return () => {
      unsubscribe()
      cancelRequests()
    }
  }, [])

  useEffect(() => {
    if (window.location.search.includes('create=1')) {
      setShowCreate(true)
    }
  }, [])

  const mountCreateDialog = useCallback((dialog: HTMLDialogElement | null) => {
    if (!dialog) return
    const opener = createTrigger.current
    dialog.showModal()
    dialog.querySelector<HTMLInputElement>('input')?.focus()
    return () => {
      dialog.close()
      opener?.focus()
    }
  }, [])

  const visibleTargetLanguages = useMemo(() => {
    if (availableLanguageCodes.length === 0) return SUPPORTED_TARGET_LANGUAGES
    return TARGET_LANGUAGE_CATALOG.filter((l) =>
      availableLanguageCodes.includes(l.code)
    )
  }, [availableLanguageCodes])

  const targetLanguageOptions = useMemo(
    () =>
      [...visibleTargetLanguages].sort((a, b) =>
        tTarget(a.code).localeCompare(tTarget(b.code))
      ),
    [tTarget, visibleTargetLanguages]
  )

  const roleOptions = useMemo(
    () =>
      [
        { value: 'user', label: t('roleUser') },
        { value: 'admin', label: t('roleAdmin') },
      ].sort((a, b) => a.label.localeCompare(b.label)),
    [t]
  )

  const statusOptions = useMemo(
    () =>
      [
        { value: 'true', label: t('active') },
        { value: 'false', label: t('inactive') },
      ].sort((a, b) => a.label.localeCompare(b.label)),
    [t]
  )

  const subscriptionOptions = useMemo(
    () =>
      [
        { value: 'none', label: tBilling('statusNone') },
        { value: 'active', label: tBilling('statusActive') },
        { value: 'trialing', label: tBilling('statusTrialing') },
        { value: 'past_due', label: tBilling('statusPastDue') },
        { value: 'unpaid', label: tBilling('statusUnpaid') },
        { value: 'paused', label: tBilling('statusPaused') },
        { value: 'incomplete', label: tBilling('statusIncomplete') },
        {
          value: 'incomplete_expired',
          label: tBilling('statusIncompleteExpired'),
        },
        { value: 'canceled', label: tBilling('statusCanceled') },
      ].sort((a, b) => a.label.localeCompare(b.label)),
    [tBilling]
  )
  const activeSubscriptionFilter = stripeEnabled ? subscriptionFilter : ''

  const loadUsers = useCallback(
    async (
      pageIndex: number,
      query: string,
      subscription: string,
      role: string,
      active: string
    ) => {
      const requestId = ++loadRequestId.current
      setListState((state) => (state === 'initial' ? 'initial' : 'loading'))
      setError('')
      try {
        const params = new URLSearchParams({
          skip: String(pageIndex * PAGE_SIZE),
          limit: String(PAGE_SIZE),
        })
        if (query.trim()) params.set('q', query.trim())
        if (subscription) params.set('subscription', subscription)
        if (role) params.set('role', role)
        if (active) params.set('is_active', active)
        const res = await apiFetch(`/api/admin/users?${params.toString()}`)
        if (requestId !== loadRequestId.current) return
        if (res.ok) {
          const data = await res.json()
          if (requestId !== loadRequestId.current) return
          setUsers(data.items)
          setTotal(data.total)
        } else if (res.status === 403) {
          setError(t('adminRequired'))
        } else {
          setError(t('usersLoadError'))
        }
      } catch {
        if (requestId === loadRequestId.current) {
          setError(t('usersLoadError'))
        }
      } finally {
        if (requestId === loadRequestId.current) {
          setListState('idle')
        }
      }
    },
    [t]
  )

  useEffect(() => {
    loadUsers(
      page,
      searchTerm,
      activeSubscriptionFilter,
      roleFilter,
      activeFilter
    )
  }, [loadUsers, page]) // eslint-disable-line react-hooks/exhaustive-deps

  useEffect(() => {
    if (page !== 0) {
      setPage(0)
    } else {
      loadUsers(
        0,
        searchTerm,
        activeSubscriptionFilter,
        roleFilter,
        activeFilter
      )
    }
  }, [activeSubscriptionFilter, roleFilter, activeFilter]) // eslint-disable-line react-hooks/exhaustive-deps

  function handleSearch() {
    const term = searchInput
    setSearchTerm(term)
    if (page !== 0) {
      setPage(0)
    } else {
      loadUsers(0, term, activeSubscriptionFilter, roleFilter, activeFilter)
    }
  }

  function clearFilters() {
    setSearchInput('')
    setSearchTerm('')
    setSubscriptionFilter('')
    setRoleFilter('')
    setActiveFilter('')
    if (page !== 0) {
      setPage(0)
    } else {
      loadUsers(0, '', '', '', '')
    }
  }

  function openCreateUser() {
    setError('')
    setShowCreate(true)
  }

  async function createUser(e: React.FormEvent) {
    e.preventDefault()
    if (createSaving) return
    setError('')
    if (!/^[a-zA-Z0-9._\s-]+$/.test(form.username)) {
      setError(t('invalidUsernameChars'))
      return
    }
    createTitle.current?.focus()
    setCreateSaving(true)
    try {
      const sanitizedUsername = form.username.replace(/\s+/g, '_').toLowerCase()
      const res = await apiFetch('/api/admin/users', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ ...form, username: sanitizedUsername }),
      })
      if (!res.ok) {
        const data = await res.json().catch(() => ({}))
        throw new Error(
          data.detail === 'Username already taken'
            ? tRegister('usernameTaken')
            : data.detail === 'Email already taken'
              ? tRegister('emailTaken')
              : t('createUserError')
        )
      }
      setShowCreate(false)
      refreshMetrics()
      setForm({
        username: '',
        email: '',
        password: '',
        display_name: '',
        native_language: 'es',
        target_language: DEFAULT_TARGET_LANGUAGE,
        role: 'user',
      })
      void loadUsers(
        page,
        searchTerm,
        activeSubscriptionFilter,
        roleFilter,
        activeFilter
      )
    } catch (err) {
      const knownErrors = [tRegister('usernameTaken'), tRegister('emailTaken')]
      setError(
        err instanceof Error && knownErrors.includes(err.message)
          ? err.message
          : t('createUserError')
      )
    } finally {
      setCreateSaving(false)
    }
  }

  async function toggleActive(user: AdminUserItem) {
    setActionBusy(`active-${user.id}`)
    try {
      const res = await apiFetch(`/api/admin/users/${user.id}`, {
        method: 'PATCH',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ is_active: !user.is_active }),
      })
      if (!res.ok) throw new Error()
      setActivePending(null)
      setUsers((current) =>
        current.map((item) =>
          item.id === user.id ? { ...item, is_active: !user.is_active } : item
        )
      )
      refreshMetrics()
      await loadUsers(
        page,
        searchTerm,
        activeSubscriptionFilter,
        roleFilter,
        activeFilter
      )
    } catch {
      setActivePending(null)
      setError(t('updateUserError'))
    } finally {
      setActionBusy(null)
    }
  }

  async function deleteUser(user: AdminUserItem) {
    if (deleteRequest.current) return
    const controller = new AbortController()
    deleteRequest.current = controller
    const { sessionVersion, user: owner } = useAuthStore.getState()
    const isCurrent = () =>
      !controller.signal.aborted &&
      useAuthStore.getState().sessionVersion === sessionVersion &&
      useAuthStore.getState().user?.id === owner?.id
    setActionBusy(`delete-${user.id}`)
    setDeleteError('')
    try {
      const res = await apiFetch(`/api/admin/users/${user.id}`, {
        method: 'DELETE',
        signal: controller.signal,
      })
      if (!isCurrent()) return
      if (!res.ok) {
        const data = await res.json().catch(() => null)
        if (!isCurrent()) return
        setDeleteError(
          res.status === 409 &&
            data?.detail === 'subscription_cancellation_required'
            ? 'cancellationRequired'
            : res.status === 409 && data?.detail === 'billing_checkout_pending'
              ? 'checkoutPending'
              : res.status === 503 &&
                  data?.detail === 'billing_verification_unavailable'
                ? 'verificationUnavailable'
                : 'failed'
        )
        return
      }
      setDeletePending(null)
      const newTotal = total - 1
      refreshMetrics()
      const maxPage = Math.max(0, Math.ceil(newTotal / PAGE_SIZE) - 1)
      const targetPage = Math.min(page, maxPage)
      if (targetPage !== page) {
        setPage(targetPage)
      } else {
        await loadUsers(
          targetPage,
          searchTerm,
          activeSubscriptionFilter,
          roleFilter,
          activeFilter
        )
      }
    } catch {
      if (isCurrent()) setDeleteError('failed')
    } finally {
      if (isCurrent()) setActionBusy(null)
      if (deleteRequest.current === controller) deleteRequest.current = null
    }
  }

  async function generateInvite() {
    setActionBusy('invite')
    setError('')
    setInviteCopied(false)
    try {
      const res = await apiFetch('/api/admin/invite', { method: 'POST' })
      if (!res.ok) throw new Error()
      const data = await res.json()
      setInviteUrl(`${window.location.origin}${data.invite_url}`)
    } catch {
      setError(t('inviteError'))
    } finally {
      setActionBusy(null)
    }
  }

  async function copyInvite() {
    if (!inviteUrl) return
    try {
      await navigator.clipboard.writeText(inviteUrl)
      setInviteCopied(true)
      window.setTimeout(() => setInviteCopied(false), 2000)
    } catch {
      setError(t('copyInviteError'))
    }
  }

  const inputCls =
    'w-full bg-fl-bg border border-fl-border px-4 py-3 font-mono text-xs text-fl-fg placeholder:text-fl-muted-4 focus:outline-none focus:border-fl-border-2 transition-colors'

  const hasFilters =
    searchTerm ||
    activeSubscriptionFilter ||
    roleFilter ||
    activeFilter ||
    searchInput

  if (listState === 'initial') {
    return <PageLoading label={t('loading')} />
  }

  return (
    <div className="mx-auto max-w-6xl space-y-4 p-6">
      <AdminPageHeader
        eyebrow={`${t('title')} / ${t('users')}`}
        title={t('users')}
        actions={
          <>
            <button
              onClick={generateInvite}
              disabled={actionBusy !== null}
              aria-busy={actionBusy === 'invite'}
              className="fl-btn-secondary"
            >
              {actionBusy === 'invite' ? (
                <Loader2 className="size-3.5 animate-spin" aria-hidden="true" />
              ) : (
                <LinkIcon className="size-4" aria-hidden="true" />
              )}
              {t('inviteBtn')}
            </button>
            <button
              ref={createTrigger}
              onClick={openCreateUser}
              className="fl-btn-primary"
            >
              <Plus className="size-4" aria-hidden="true" />
              {t('createUserBtn')}
            </button>
          </>
        }
      />

      <AdminNav />

      {isAdmin && (
        <div className="space-y-2">
          <div className="grid gap-3 md:grid-cols-3">
            <AdminMetric
              label={t('userMetricsActive')}
              value={metrics?.users_active ?? '—'}
              icon={UserCheck}
            />
            <AdminMetric
              label={t('userMetricsSubscribed')}
              value={metrics?.subscriptions_active ?? '—'}
              icon={CreditCard}
            />
            <AdminMetric
              label={t('userMetricsTotal')}
              value={metrics?.users_total ?? '—'}
              icon={Users}
            />
          </div>
          {metricsFailed && (
            <p role="alert" className="text-fl-error-fg text-sm">
              {tCommon('errorMessage')}{' '}
              <button onClick={refreshMetrics} className="fl-btn-text">
                {tCommon('retry')}
              </button>
            </p>
          )}
        </div>
      )}

      {inviteUrl && (
        <div className="border-fl-border bg-fl-surface border px-5 py-4">
          <div className="mb-2 flex flex-wrap items-center justify-between gap-2">
            <p className="text-fl-label text-fl-muted-2 font-mono tracking-widest uppercase">
              {t('inviteLink')}
            </p>
            <button
              onClick={copyInvite}
              className="fl-btn-secondary fl-btn-compact"
            >
              {inviteCopied ? (
                <Check className="size-4" aria-hidden="true" />
              ) : (
                <Clipboard className="size-4" aria-hidden="true" />
              )}
              {inviteCopied ? t('inviteCopied') : t('copyLink')}
            </button>
          </div>
          <p className="text-fl-muted-1 font-mono text-xs break-all">
            {inviteUrl}
          </p>
          <p className="text-fl-hint text-fl-muted-4 mt-2 font-mono">
            {t('inviteExpiry')}
          </p>
        </div>
      )}

      {error && (
        <div className="border-fl-error/40 text-fl-error border px-4 py-3 font-mono text-xs">
          {error}
        </div>
      )}

      <div className="border-fl-border bg-fl-surface border">
        <div className="border-fl-border flex flex-wrap items-center gap-2 border-b px-5 py-4">
          <span className="text-fl-label text-fl-muted-2">●</span>
          <span className="text-fl-label text-fl-muted-2 font-mono tracking-widest uppercase">
            {t('users')}
          </span>
          {loading && (
            <Loader2
              className="text-fl-muted-3 size-3.5 animate-spin"
              aria-hidden="true"
            />
          )}
          <span className="text-fl-hint text-fl-muted-4 ml-auto font-mono tracking-widest uppercase">
            {total} {t('total')}
          </span>
        </div>

        <div
          className={`border-fl-border grid gap-2 border-b px-5 py-3 ${
            stripeEnabled
              ? 'lg:grid-cols-[minmax(14rem,1fr)_auto_auto_auto_auto]'
              : 'lg:grid-cols-[minmax(14rem,1fr)_auto_auto_auto]'
          }`}
        >
          <div className="flex min-w-0">
            <input
              type="search"
              placeholder={t('searchPlaceholder')}
              value={searchInput}
              onChange={(e) => setSearchInput(e.target.value)}
              onKeyDown={(e) => {
                if (e.key === 'Enter') handleSearch()
              }}
              autoCorrect="off"
              autoCapitalize="none"
              spellCheck={false}
              className="bg-fl-bg border-fl-border text-fl-fg placeholder:text-fl-muted-4 focus:border-fl-border-2 min-w-0 flex-1 border px-4 py-2 font-mono text-xs transition-colors focus:outline-none"
            />
            <button
              type="button"
              onClick={handleSearch}
              className="fl-btn-icon fl-btn-secondary -ml-px"
              aria-label={t('searchAction')}
            >
              <Search className="size-4" aria-hidden="true" />
            </button>
          </div>
          <select
            value={roleFilter}
            onChange={(e) => setRoleFilter(e.target.value)}
            className="bg-fl-bg border-fl-border text-fl-fg focus:border-fl-border-2 appearance-none border px-4 py-2 font-mono text-xs transition-colors focus:outline-none"
            aria-label={t('roleFilter')}
          >
            <option value="">{t('allRoles')}</option>
            {roleOptions.map((option) => (
              <option key={option.value} value={option.value}>
                {option.label}
              </option>
            ))}
          </select>
          <select
            value={activeFilter}
            onChange={(e) => setActiveFilter(e.target.value)}
            className="bg-fl-bg border-fl-border text-fl-fg focus:border-fl-border-2 appearance-none border px-4 py-2 font-mono text-xs transition-colors focus:outline-none"
            aria-label={t('statusFilter')}
          >
            <option value="">{t('allStatuses')}</option>
            {statusOptions.map((option) => (
              <option key={option.value} value={option.value}>
                {option.label}
              </option>
            ))}
          </select>
          {stripeEnabled && (
            <select
              value={subscriptionFilter}
              onChange={(e) => setSubscriptionFilter(e.target.value)}
              className="bg-fl-bg border-fl-border text-fl-fg focus:border-fl-border-2 appearance-none border px-4 py-2 font-mono text-xs transition-colors focus:outline-none"
              aria-label={t('subscriptionFilter')}
            >
              <option value="">{t('allSubscriptions')}</option>
              {subscriptionOptions.map((option) => (
                <option key={option.value} value={option.value}>
                  {option.label}
                </option>
              ))}
            </select>
          )}
          <button
            type="button"
            onClick={clearFilters}
            disabled={!hasFilters}
            className="fl-btn-secondary"
          >
            <FilterX className="size-4" aria-hidden="true" />
            {t('clearFilters')}
          </button>
        </div>

        {loading && users.length === 0 ? (
          <PageLoading fullScreen={false} label={t('loading')} />
        ) : users.length === 0 ? (
          <p className="text-fl-muted-2 px-6 py-10 text-center font-mono text-xs">
            {t('noUsers')}
          </p>
        ) : (
          <>
            <div className="hidden lg:block">
              <table className="w-full table-fixed border-collapse">
                <thead>
                  <tr className="border-fl-border border-b">
                    <th
                      className={`text-fl-label text-fl-muted-4 px-5 py-3 text-left font-mono tracking-widest uppercase ${stripeEnabled ? 'w-[25%]' : 'w-[30%]'}`}
                    >
                      {t('userColumn')}
                    </th>
                    <th
                      className={`text-fl-label text-fl-muted-4 px-5 py-3 text-left font-mono tracking-widest uppercase ${stripeEnabled ? 'w-[25%]' : 'w-[30%]'}`}
                    >
                      {t('fieldEmail')}
                    </th>
                    <th
                      className={`text-fl-label text-fl-muted-4 px-5 py-3 text-left font-mono tracking-widest uppercase ${stripeEnabled ? 'w-[12.5%]' : 'w-[15%]'}`}
                    >
                      {t('role')}
                    </th>
                    <th
                      className={`text-fl-label text-fl-muted-4 px-5 py-3 text-left font-mono tracking-widest uppercase ${stripeEnabled ? 'w-[12.5%]' : 'w-[15%]'}`}
                    >
                      {t('status')}
                    </th>
                    {stripeEnabled && (
                      <th className="text-fl-label text-fl-muted-4 w-[15%] px-5 py-3 text-left font-mono tracking-widest uppercase">
                        {t('fieldSubscription')}
                      </th>
                    )}
                    <th className="text-fl-label text-fl-muted-4 w-[10%] px-5 py-3 text-right font-mono tracking-widest uppercase">
                      {t('actions')}
                    </th>
                  </tr>
                </thead>
                <tbody>
                  {users.map((u) => (
                    <tr
                      key={u.id}
                      className="border-fl-border hover:bg-fl-bg/60 border-b last:border-0"
                    >
                      <td className="px-5 py-4 align-middle">
                        <p className="text-fl-fg truncate font-mono text-sm">
                          {u.display_name}
                        </p>
                        <p className="text-fl-label text-fl-muted-3 truncate font-mono">
                          #{u.id} /{' '}
                          <span id={`user-row-${u.id}`}>
                            @{u.username.toLowerCase()}
                          </span>{' '}
                          / {u.native_language}
                        </p>
                      </td>
                      <td className="text-fl-muted-2 truncate px-5 py-4 align-middle font-mono text-xs">
                        {u.email || '—'}
                      </td>
                      <td className="px-5 py-4 align-middle">
                        <span
                          className={`text-fl-hint border px-2 py-0.5 font-mono tracking-widest uppercase ${
                            u.role === 'admin'
                              ? 'border-fl-fg/40 text-fl-fg'
                              : 'border-fl-border text-fl-muted-2'
                          }`}
                        >
                          {u.role === 'admin' ? t('roleAdmin') : t('roleUser')}
                        </span>
                      </td>
                      <td className="px-5 py-4 align-middle">
                        <span
                          className={`text-fl-hint border px-2 py-0.5 font-mono tracking-widest uppercase ${
                            u.is_active
                              ? 'border-green-500/40 text-green-400'
                              : 'border-fl-error/30 text-fl-error-fg'
                          }`}
                        >
                          {u.is_active ? t('active') : t('inactive')}
                        </span>
                      </td>
                      {stripeEnabled && (
                        <td className="px-5 py-4 align-middle">
                          <span
                            className={`text-fl-hint border px-2 py-0.5 font-mono tracking-widest uppercase ${statusBadgeClass(u.subscription_status)}`}
                          >
                            {subscriptionLabel(u.subscription_status, tBilling)}
                          </span>
                        </td>
                      )}
                      <td className="px-5 py-4 align-middle">
                        <div className="flex justify-end gap-1">
                          <Link
                            href={`/admin/users/${u.id}`}
                            className="fl-btn-icon fl-btn-secondary fl-btn-compact"
                            aria-label={t('viewStats')}
                            aria-describedby={`user-row-${u.id}`}
                            title={t('viewStats')}
                          >
                            <ChartColumn
                              className="size-4"
                              aria-hidden="true"
                            />
                          </Link>
                          <button
                            onClick={() => setActivePending(u)}
                            disabled={
                              u.id === currentUserId ||
                              actionBusy !== null ||
                              loading
                            }
                            className={`fl-btn-icon fl-btn-compact ${u.is_active ? 'fl-btn-danger-outline' : 'fl-btn-secondary'}`}
                            aria-describedby={`user-row-${u.id}`}
                            aria-label={
                              u.is_active ? t('deactivate') : t('activate')
                            }
                            title={
                              u.id === currentUserId
                                ? t('cannotDeactivateSelf')
                                : u.is_active
                                  ? t('deactivate')
                                  : t('activate')
                            }
                          >
                            {actionBusy === `active-${u.id}` ? (
                              <Loader2
                                className="size-3.5 animate-spin"
                                aria-hidden="true"
                              />
                            ) : u.is_active ? (
                              <UserMinus
                                className="size-4"
                                aria-hidden="true"
                              />
                            ) : (
                              <UserCheck
                                className="size-4"
                                aria-hidden="true"
                              />
                            )}
                          </button>
                          <button
                            onClick={() => setDeletePending(u)}
                            disabled={
                              u.id === currentUserId || actionBusy !== null
                            }
                            className="fl-btn-icon fl-btn-danger-outline fl-btn-compact"
                            aria-label={t('delete')}
                            aria-describedby={`user-row-${u.id}`}
                            title={
                              u.id === currentUserId
                                ? t('cannotDeleteSelf')
                                : t('delete')
                            }
                          >
                            {actionBusy === `delete-${u.id}` ? (
                              <Loader2
                                className="size-3.5 animate-spin"
                                aria-hidden="true"
                              />
                            ) : (
                              <Trash2 className="size-4" aria-hidden="true" />
                            )}
                          </button>
                        </div>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>

            <div className="lg:hidden">
              {users.map((u, i) => (
                <div
                  key={u.id}
                  className={`space-y-3 px-4 py-4 ${i < users.length - 1 ? 'border-fl-border border-b' : ''}`}
                >
                  <div className="min-w-0 space-y-1">
                    <div className="flex flex-wrap items-center gap-2">
                      <span className="text-fl-fg font-mono text-sm">
                        {u.display_name}
                      </span>
                      <span
                        className={`text-fl-hint border px-2 py-0.5 font-mono tracking-widest uppercase ${
                          u.role === 'admin'
                            ? 'border-fl-fg/40 text-fl-fg'
                            : 'border-fl-border text-fl-muted-2'
                        }`}
                      >
                        {u.role === 'admin' ? t('roleAdmin') : t('roleUser')}
                      </span>
                      <span
                        className={`text-fl-hint border px-2 py-0.5 font-mono tracking-widest uppercase ${
                          u.is_active
                            ? 'border-green-500/40 text-green-400'
                            : 'border-fl-error/30 text-fl-error-fg'
                        }`}
                      >
                        {u.is_active ? t('active') : t('inactive')}
                      </span>
                    </div>
                    <p className="text-fl-label text-fl-muted-2 font-mono break-all">
                      <span className="text-fl-muted-4">#{u.id}</span> /{' '}
                      <span id={`user-card-${u.id}`}>
                        {u.username.toLowerCase()}
                      </span>{' '}
                      {u.email ? `/ ${u.email}` : ''} / {u.native_language}
                    </p>
                    {stripeEnabled && (
                      <span
                        className={`text-fl-hint inline-flex border px-2 py-0.5 font-mono tracking-widest uppercase ${statusBadgeClass(u.subscription_status)}`}
                      >
                        {subscriptionLabel(u.subscription_status, tBilling)}
                      </span>
                    )}
                  </div>
                  <div className="flex flex-wrap gap-2">
                    <Link
                      href={`/admin/users/${u.id}`}
                      className="fl-btn-secondary"
                    >
                      <ChartColumn className="size-4" aria-hidden="true" />
                      {t('viewStats')}
                    </Link>
                    <button
                      onClick={() => setActivePending(u)}
                      disabled={
                        u.id === currentUserId || actionBusy !== null || loading
                      }
                      className={
                        u.is_active
                          ? 'fl-btn-danger-outline'
                          : 'fl-btn-secondary'
                      }
                      aria-describedby={`user-card-${u.id}`}
                    >
                      {actionBusy === `active-${u.id}` && (
                        <Loader2
                          className="size-3.5 animate-spin"
                          aria-hidden="true"
                        />
                      )}
                      {u.is_active ? t('deactivate') : t('activate')}
                    </button>
                    <button
                      onClick={() => setDeletePending(u)}
                      disabled={u.id === currentUserId || actionBusy !== null}
                      className="fl-btn-danger-outline"
                      aria-describedby={`user-card-${u.id}`}
                    >
                      {actionBusy === `delete-${u.id}` ? (
                        <Loader2
                          className="size-3.5 animate-spin"
                          aria-hidden="true"
                        />
                      ) : (
                        <Trash2 className="size-4" aria-hidden="true" />
                      )}
                      {t('delete')}
                    </button>
                  </div>
                </div>
              ))}
            </div>
          </>
        )}
      </div>

      <Pagination
        page={page}
        totalPages={Math.ceil(total / PAGE_SIZE)}
        loading={loading}
        onPageChange={setPage}
        prevLabel={t('prevPage')}
        nextLabel={t('nextPage')}
      />

      {showCreate && (
        <dialog
          ref={mountCreateDialog}
          aria-labelledby="admin-create-user-title"
          aria-describedby="admin-create-user-description"
          className="fixed inset-0 m-0 h-full max-h-none w-full max-w-none items-center justify-center bg-transparent p-4 backdrop:bg-black/70 backdrop:backdrop-blur-sm open:flex"
          onCancel={(event) => {
            event.preventDefault()
            if (!createSaving) setShowCreate(false)
          }}
          onClick={(event) => {
            if (event.target === event.currentTarget && !createSaving) {
              setShowCreate(false)
            }
          }}
        >
          <div className="border-fl-border bg-fl-surface text-fl-fg max-h-[calc(100vh-2rem)] w-full max-w-md overflow-y-auto border shadow-2xl">
            <div className="border-fl-border flex items-start justify-between gap-4 border-b px-6 py-5">
              <div>
                <div className="flex items-center gap-2">
                  <UserPlus
                    className="text-fl-muted-2 size-4"
                    aria-hidden="true"
                  />
                  <h2
                    ref={createTitle}
                    tabIndex={-1}
                    id="admin-create-user-title"
                    className="text-fl-fg font-mono text-sm tracking-widest uppercase"
                  >
                    {t('createUser')}
                  </h2>
                </div>
                <p
                  id="admin-create-user-description"
                  className="text-fl-muted-2 mt-2 font-mono text-xs"
                >
                  {t('createUserSheetDesc')}
                </p>
              </div>
              <button
                type="button"
                disabled={createSaving}
                onClick={() => setShowCreate(false)}
                className="fl-btn-icon"
                aria-label={tCommon('cancel')}
              >
                <X className="size-4" aria-hidden="true" />
              </button>
            </div>

            <form
              id="admin-create-user-form"
              onSubmit={createUser}
              className="space-y-4 px-6 py-5"
            >
              {error && (
                <div
                  role="alert"
                  className="border-fl-error/40 text-fl-error border px-4 py-3 font-mono text-xs"
                >
                  {error}
                </div>
              )}
              {[
                {
                  key: 'username',
                  label: t('fieldUsername'),
                  required: true,
                  type: 'text',
                },
                {
                  key: 'email',
                  label: t('fieldEmail'),
                  required: true,
                  type: 'email',
                },
                {
                  key: 'password',
                  label: t('fieldPassword'),
                  required: true,
                  type: 'password',
                },
                {
                  key: 'display_name',
                  label: t('fieldDisplayName'),
                  required: true,
                  type: 'text',
                },
              ].map(({ key, label, required, type }) => (
                <label key={key} className="block">
                  <span className="text-fl-muted-3 mb-1 block font-mono text-xs tracking-widest uppercase">
                    {label}
                  </span>
                  <input
                    type={type}
                    required={required}
                    disabled={createSaving}
                    value={form[key as keyof typeof form]}
                    onChange={(e) =>
                      setForm({ ...form, [key]: e.target.value })
                    }
                    autoCorrect={
                      type === 'email' || type === 'password'
                        ? 'off'
                        : undefined
                    }
                    autoCapitalize={
                      type === 'email' || type === 'password'
                        ? 'none'
                        : undefined
                    }
                    spellCheck={
                      type === 'email' || type === 'password'
                        ? false
                        : undefined
                    }
                    className={inputCls}
                  />
                </label>
              ))}
              <label className="block">
                <span className="text-fl-muted-3 mb-1 block font-mono text-xs tracking-widest uppercase">
                  {t('fieldNativeLanguage')}
                </span>
                <select
                  disabled={createSaving}
                  value={form.native_language}
                  onChange={(e) =>
                    setForm({ ...form, native_language: e.target.value })
                  }
                  className={inputCls + ' appearance-none'}
                >
                  {[...NATIVE_LANGUAGES]
                    .sort((a, b) => tLang(a).localeCompare(tLang(b), locale))
                    .map((code) => (
                      <option key={code} value={code}>
                        {tLang(code)}
                      </option>
                    ))}
                </select>
              </label>
              <label className="block">
                <span className="text-fl-muted-3 mb-1 block font-mono text-xs tracking-widest uppercase">
                  {t('fieldTargetLanguage')}
                </span>
                <select
                  disabled={createSaving}
                  value={form.target_language}
                  onChange={(e) =>
                    setForm({ ...form, target_language: e.target.value })
                  }
                  className={inputCls + ' appearance-none'}
                >
                  {targetLanguageOptions.map((lang) => (
                    <option key={lang.code} value={lang.code}>
                      {tTarget(lang.code)}
                    </option>
                  ))}
                </select>
              </label>
              <label className="block">
                <span className="text-fl-muted-3 mb-1 block font-mono text-xs tracking-widest uppercase">
                  {t('fieldRole')}
                </span>
                <select
                  disabled={createSaving}
                  value={form.role}
                  onChange={(e) => setForm({ ...form, role: e.target.value })}
                  className={inputCls + ' appearance-none'}
                >
                  {roleOptions.map((option) => (
                    <option key={option.value} value={option.value}>
                      {option.label}
                    </option>
                  ))}
                </select>
              </label>
            </form>

            <div className="border-fl-border grid grid-cols-2 gap-2 border-t px-6 py-5">
              <button
                type="button"
                disabled={createSaving}
                onClick={() => setShowCreate(false)}
                className="fl-btn-secondary"
              >
                {tCommon('cancel')}
              </button>
              <button
                type="submit"
                form="admin-create-user-form"
                disabled={createSaving}
                aria-busy={createSaving}
                className="fl-btn-primary"
              >
                {createSaving && (
                  <Loader2
                    className="size-3.5 animate-spin"
                    aria-hidden="true"
                  />
                )}
                {t('submitCreate')}
              </button>
            </div>
          </div>
        </dialog>
      )}

      <ConfirmDialog
        open={activePending !== null}
        title={
          activePending?.is_active ? t('deactivateUser') : t('activateUser')
        }
        message={
          activePending?.is_active
            ? t('deactivateUserMessage')
            : t('activateUserMessage')
        }
        confirmLabel={
          activePending?.is_active ? t('deactivate') : t('activate')
        }
        danger={activePending?.is_active}
        confirming={actionBusy === `active-${activePending?.id}`}
        onConfirm={() => activePending && toggleActive(activePending)}
        onCancel={() => setActivePending(null)}
      />

      <ConfirmDialog
        open={deletePending !== null}
        title={t('deleteUser')}
        message={t('deleteUserMessage')}
        confirmLabel={t('deleteConfirm')}
        confirming={actionBusy === `delete-${deletePending?.id}`}
        error={deleteError ? tDeletion(deleteError) : undefined}
        danger
        onConfirm={() => deletePending && deleteUser(deletePending)}
        onCancel={() => {
          setDeletePending(null)
          setDeleteError('')
        }}
      />
    </div>
  )
}

function subscriptionLabel(
  status: string,
  tBilling: (
    key:
      | 'statusActive'
      | 'statusTrialing'
      | 'statusPastDue'
      | 'statusUnpaid'
      | 'statusPaused'
      | 'statusIncomplete'
      | 'statusIncompleteExpired'
      | 'statusCanceled'
      | 'statusNone'
  ) => string
) {
  switch (status) {
    case 'active':
      return tBilling('statusActive')
    case 'trialing':
      return tBilling('statusTrialing')
    case 'past_due':
      return tBilling('statusPastDue')
    case 'unpaid':
      return tBilling('statusUnpaid')
    case 'paused':
      return tBilling('statusPaused')
    case 'incomplete':
      return tBilling('statusIncomplete')
    case 'incomplete_expired':
      return tBilling('statusIncompleteExpired')
    case 'canceled':
      return tBilling('statusCanceled')
    default:
      return tBilling('statusNone')
  }
}
