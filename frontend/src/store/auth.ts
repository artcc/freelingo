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
  subscription_provider?: 'apple' | 'android' | 'stripe' | null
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

type LanguagePreferenceField = 'ui_locale' | 'native_language'
export type LanguagePreferences = Partial<
  Record<LanguagePreferenceField, string>
>
type PreferenceRevisions = Record<
  LanguagePreferenceField | 'marketing_email_opt_in' | 'conversationTiming',
  number
>

export interface MarketingEmailRequest {
  phase: 'saving' | 'checking' | 'unknown'
  requested: boolean
}

interface AuthStore {
  sessionVersion: number
  accessToken: string | null
  user: User | null
  marketingEmailSave: MarketingEmailRequest | 'failed' | null
  profileSaving: boolean
  /** Only the request holding this session's lock may publish timings or release it. */
  conversationTimingSave: symbol | null
  /** Counters protect confirmed preferences from older full-profile responses. */
  preferenceRevisions: PreferenceRevisions
  languagePreferenceSave: LanguagePreferences | null
  startSession: (access: string) => void
  setTokens: (access: string) => void
  setUser: (user: User, revisionsAtRequest?: PreferenceRevisions) => void
  setDismissedDashboardBannerRevision: (revision: number) => void
  logout: () => void
}

export const useAuthStore = create<AuthStore>((set) => ({
  sessionVersion: 0,
  accessToken: null,
  user: null,
  marketingEmailSave: null,
  profileSaving: false,
  conversationTimingSave: null,
  preferenceRevisions: {
    conversationTiming: 0,
    marketing_email_opt_in: 0,
    ui_locale: 0,
    native_language: 0,
  },
  languagePreferenceSave: null,
  startSession: (access: string) =>
    set((state) => ({
      sessionVersion: state.sessionVersion + 1,
      accessToken: access,
      user: null,
      marketingEmailSave: null,
      profileSaving: false,
      conversationTimingSave: null,
      languagePreferenceSave: null,
    })),
  // Token rotation preserves the session identity used by in-flight requests.
  setTokens: (access: string) => set({ accessToken: access }),
  setUser: (user, revisionsAtRequest) =>
    set((state) => {
      const current = state.user
      const sameAccount = current?.id === user.id
      if (sameAccount && revisionsAtRequest !== undefined) {
        if (
          state.preferenceRevisions.conversationTiming !==
          revisionsAtRequest.conversationTiming
        ) {
          user = {
            ...user,
            conversation_max_duration: current.conversation_max_duration,
            conversation_inactivity_timeout:
              current.conversation_inactivity_timeout,
            conversation_speech_pause: current.conversation_speech_pause,
          }
        }
        for (const field of [
          'marketing_email_opt_in',
          'native_language',
          'ui_locale',
        ] as const) {
          if (state.preferenceRevisions[field] !== revisionsAtRequest[field]) {
            user = { ...user, [field]: current[field] }
          }
        }
      }
      return {
        user,
        marketingEmailSave: sameAccount ? state.marketingEmailSave : null,
        profileSaving: sameAccount && state.profileSaving,
        conversationTimingSave: sameAccount
          ? state.conversationTimingSave
          : null,
        languagePreferenceSave: sameAccount
          ? state.languagePreferenceSave
          : null,
      }
    }),
  setDismissedDashboardBannerRevision: (revision: number) =>
    set((state) => ({
      user: state.user
        ? { ...state.user, dismissed_dashboard_banner_revision: revision }
        : null,
    })),
  logout: () => {
    if (typeof window !== 'undefined') {
      try {
        localStorage.removeItem(TOUR_STORAGE_KEY)
      } catch {
        // Clearing the in-memory session must not depend on browser storage.
      }
    }
    set((state) => ({
      sessionVersion: state.sessionVersion + 1,
      accessToken: null,
      user: null,
      marketingEmailSave: null,
      profileSaving: false,
      conversationTimingSave: null,
      languagePreferenceSave: null,
    }))
  },
}))
