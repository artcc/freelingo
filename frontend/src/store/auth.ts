import { create } from 'zustand'

import { TOUR_STORAGE_KEY } from '@/lib/onboarding-tour'
import { useConfigStore } from '@/store/config'

export type SubscriptionStatus =
  | 'none'
  | 'incomplete'
  | 'incomplete_expired'
  | 'trialing'
  | 'active'
  | 'past_due'
  | 'canceled'
  | 'unpaid'
  | 'paused'

export interface User {
  id: number
  username: string
  displayName: string
  email?: string
  marketing_email_opt_in?: boolean
  native_language?: string
  target_language?: string
  ui_locale?: string | null
  role: 'admin' | 'user'
  conversation_max_duration: number
  conversation_inactivity_timeout: number
  conversation_speech_pause?: number
  avatar?: string | null
  is_verified?: boolean
  bio?: string | null
  learning_goals?: string[] | null
  subscription_status?: SubscriptionStatus
  subscription_ends_at?: string | null
  cancel_at_period_end?: boolean
  trial_used?: boolean
  assessment_voice_trial_used?: boolean
  freemium_trial_ends_at?: string | null
  freemium_trial_used?: boolean
  dismissed_dashboard_banner_revision?: number | null
}

/** Returns true when the user has an active/trialing subscription, or when Stripe is disabled (self-hosted). */
export function isSubscribed(
  user: User | null,
  stripeEnabled: boolean
): boolean {
  if (!stripeEnabled) return true
  if (!user) return false
  return (
    user.subscription_status === 'active' ||
    user.subscription_status === 'trialing'
  )
}

export function needsPaymentRecovery(
  user: Pick<User, 'subscription_status'> | null
): boolean {
  return (
    user?.subscription_status === 'past_due' ||
    user?.subscription_status === 'unpaid' ||
    user?.subscription_status === 'paused'
  )
}

export function isFreemiumTrialActive(
  user: User | null,
  stripeEnabled: boolean
): boolean {
  if (!stripeEnabled) return false
  if (!useConfigStore.getState().freemiumTrialEnabled) return false
  if (!user?.freemium_trial_ends_at) return false
  return new Date(user.freemium_trial_ends_at) > new Date()
}

interface AuthStore {
  sessionVersion: number
  accessToken: string | null
  user: User | null
  /** A boolean is the requested value while the authenticated PATCH is pending. */
  marketingEmailSave: boolean | 'failed' | null
  /** Advances on a confirmed save, even when two toggles return to the original value. */
  marketingEmailRevision: number
  startSession: (access: string) => void
  setTokens: (access: string) => void
  setUser: (user: User, marketingEmailRevisionAtRequest?: number) => void
  setDismissedDashboardBannerRevision: (revision: number) => void
  logout: () => void
}

export const useAuthStore = create<AuthStore>((set) => ({
  sessionVersion: 0,
  accessToken: null,
  user: null,
  marketingEmailSave: null,
  marketingEmailRevision: 0,
  startSession: (access: string) =>
    set((state) => ({
      sessionVersion: state.sessionVersion + 1,
      accessToken: access,
      user: null,
      marketingEmailSave: null,
    })),
  // Token rotation preserves the session identity used by in-flight requests.
  setTokens: (access: string) => set({ accessToken: access }),
  setUser: (user, marketingEmailRevisionAtRequest) =>
    set((state) => ({
      user:
        marketingEmailRevisionAtRequest !== undefined &&
        state.marketingEmailRevision !== marketingEmailRevisionAtRequest &&
        state.user?.id === user.id
          ? { ...user, marketing_email_opt_in: state.user.marketing_email_opt_in }
          : user,
      marketingEmailSave:
        user.id === state.user?.id ? state.marketingEmailSave : null,
    })),
  setDismissedDashboardBannerRevision: (revision: number) =>
    set((state) => ({
      user: state.user
        ? { ...state.user, dismissed_dashboard_banner_revision: revision }
        : null,
    })),
  logout: () => {
    if (typeof window !== 'undefined') {
      localStorage.removeItem(TOUR_STORAGE_KEY)
    }
    set((state) => ({
      sessionVersion: state.sessionVersion + 1,
      accessToken: null,
      user: null,
      marketingEmailSave: null,
    }))
  },
}))
