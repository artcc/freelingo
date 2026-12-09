'use client'

import { useEffect, useRef, useState } from 'react'
import { useTranslations } from 'next-intl'
import { apiFetch } from '@/lib/api'
import { useAuthStore } from '@/store/auth'
import { useConfigStore } from '@/store/config'
import { useRouter } from 'next/navigation'
import { ConfirmDialog } from '@/components/ui/confirm-dialog'
import { useLogout } from '@/hooks/useLogout'
import { useBillingPortal } from '@/hooks/useBillingPortal'
import { ProfileSection } from '@/components/settings/ProfileSection'
import { MemoriesSection } from '@/components/settings/MemoriesSection'
import { PrivacySection } from '@/components/settings/PrivacySection'

export default function AccountSettingsPage() {
  const t = useTranslations('settings')
  const tCommon = useTranslations('common')
  const stripeEnabled = useConfigStore((s) => s.stripeEnabled)
  const user = useAuthStore((s) => s.user)
  const sessionVersion = useAuthStore((s) => s.sessionVersion)
  const logout = useAuthStore((s) => s.logout)
  const router = useRouter()
  const handleLogout = useLogout()

  const [logoutConfirm, setLogoutConfirm] = useState(false)
  const [deleteConfirm, setDeleteConfirm] = useState(false)
  const [deleting, setDeleting] = useState(false)
  const [deleteError, setDeleteError] = useState('')
  const deleteRequest = useRef<AbortController | null>(null)
  const cancellationRequired =
    stripeEnabled &&
    !user?.cancel_at_period_end &&
    [
      'active',
      'trialing',
      'past_due',
      'unpaid',
      'paused',
      'incomplete',
    ].includes(user?.subscription_status ?? '')

  useEffect(() => {
    const unsubscribe = useAuthStore.subscribe((state, previous) => {
      if (
        state.sessionVersion !== previous.sessionVersion ||
        state.user?.id !== previous.user?.id
      ) {
        deleteRequest.current?.abort()
        deleteRequest.current = null
        setDeleting(false)
        setDeleteConfirm(false)
        setDeleteError('')
      }
    })
    return () => {
      unsubscribe()
      deleteRequest.current?.abort()
      deleteRequest.current = null
    }
  }, [])

  async function handleDeleteAccount() {
    if (deleteRequest.current) return
    const controller = new AbortController()
    deleteRequest.current = controller
    const { sessionVersion, user: owner } = useAuthStore.getState()
    const isCurrent = () =>
      !controller.signal.aborted &&
      useAuthStore.getState().sessionVersion === sessionVersion &&
      useAuthStore.getState().user?.id === owner?.id
    setDeleting(true)
    setDeleteError('')
    try {
      const res = await apiFetch('/api/auth/me', {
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
      logout()
      router.push('/login')
    } catch {
      if (isCurrent()) setDeleteError('failed')
    } finally {
      if (isCurrent()) setDeleting(false)
      if (deleteRequest.current === controller) deleteRequest.current = null
    }
  }

  return (
    <>
      <ProfileSection title={t('cardProfileAccess')} />
      {user && (
        <section
          id="memories"
          aria-label={t('sectionMemory')}
          key={`${sessionVersion}:${user.id}`}
        >
          <MemoriesSection />
        </section>
      )}
      <PrivacySection />
      <div className="border-fl-border bg-fl-surface border p-6">
        <div className="border-fl-border mb-4 flex items-center gap-2 border-b pb-4">
          <span className="text-fl-label text-fl-muted-2">●</span>
          <span className="text-fl-label text-fl-muted-2 font-mono tracking-widest uppercase">
            {t('cardSessionSecurity')}
          </span>
        </div>
        <div className="space-y-2">
          <button
            onClick={() => setLogoutConfirm(true)}
            className="text-fl-label text-fl-muted-2 border-fl-border hover:text-fl-error hover:border-fl-error/40 w-full border py-3 font-mono tracking-widest uppercase transition-colors"
          >
            {tCommon('logout')}
          </button>
        </div>
      </div>
      {user && user.role !== 'admin' && (
        <div className="border-fl-error/40 bg-fl-surface border p-6">
          <button
            onClick={() => {
              setDeleteError('')
              setDeleteConfirm(true)
            }}
            disabled={deleting}
            className="text-fl-label text-fl-error border-fl-error/40 hover:border-fl-error/70 w-full border py-3 font-mono tracking-widest uppercase transition-colors disabled:opacity-40"
          >
            {t('deleteAccount')}
          </button>
        </div>
      )}

      <ConfirmDialog
        open={logoutConfirm}
        title={tCommon('logoutConfirmTitle')}
        message={tCommon('logoutConfirmMessage')}
        confirmLabel={tCommon('logout')}
        onConfirm={handleLogout}
        onCancel={() => setLogoutConfirm(false)}
      />

      {deleteConfirm && (
        <DeleteAccountDialog
          deleting={deleting}
          error={deleteError}
          cancellationRequired={cancellationRequired}
          onConfirm={handleDeleteAccount}
          onCancel={() => setDeleteConfirm(false)}
        />
      )}
    </>
  )
}

// The dialog owns portal work so closing it also cancels pending navigation.
function DeleteAccountDialog({
  deleting,
  error,
  cancellationRequired,
  onConfirm,
  onCancel,
}: {
  deleting: boolean
  error: string
  cancellationRequired: boolean
  onConfirm: () => void
  onCancel: () => void
}) {
  const t = useTranslations('settings')
  const tDeletion = useTranslations('accountDeletion')
  const {
    openPortal,
    loading: portalLoading,
    error: portalError,
  } = useBillingPortal()
  const showCancellation =
    error === 'cancellationRequired' || (!error && cancellationRequired)

  return (
    <ConfirmDialog
      open
      title={t('deleteAccountTitle')}
      message={t('deleteAccountMessage')}
      confirmLabel={t('deleteAccountConfirm')}
      confirming={deleting || portalLoading}
      error={
        showCancellation ? (
          <>
            {tDeletion('cancellationRequired')}{' '}
            <button
              type="button"
              onClick={openPortal}
              disabled={deleting || portalLoading}
              aria-busy={portalLoading}
              className="underline underline-offset-4 disabled:opacity-50"
            >
              {tDeletion('manageSubscription')}
            </button>
            {portalError && <span className="mt-2 block">{portalError}</span>}
          </>
        ) : error ? (
          tDeletion(error)
        ) : undefined
      }
      danger
      onConfirm={onConfirm}
      onCancel={onCancel}
    />
  )
}
