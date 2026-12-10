'use client'

import { useTranslations } from 'next-intl'

export interface DurationOption {
  weeks: number
  daysPerWeek: number
  intensity: 'intensive' | 'standard' | 'relaxed' | 'very_relaxed'
}

export const DURATION_OPTIONS: DurationOption[] = [
  { weeks: 4, daysPerWeek: 5, intensity: 'intensive' },
  { weeks: 8, daysPerWeek: 5, intensity: 'standard' },
  { weeks: 12, daysPerWeek: 4, intensity: 'relaxed' },
  { weeks: 16, daysPerWeek: 3, intensity: 'very_relaxed' },
]

export const GOAL_OPTIONS = [
  { id: 'grammar' },
  { id: 'vocabulary' },
  { id: 'reading' },
  { id: 'writing' },
  { id: 'conversation' },
  { id: 'listening' },
]

interface Props {
  selectedWeeks: number
  selectedGoals: string[]
  onSelectDuration: (option: DurationOption) => void
  onToggleGoal: (goal: string) => void
  onConfirm: () => void
  onBack: () => void
  cefr_level: string
  loading: boolean
  error: string
}

export default function DurationSelector({
  selectedWeeks,
  selectedGoals,
  onSelectDuration,
  onToggleGoal,
  onConfirm,
  onBack,
  cefr_level,
  loading,
  error,
}: Props) {
  const t = useTranslations('assessment')
  const tCommon = useTranslations('common')
  const selected =
    DURATION_OPTIONS.find((o) => o.weeks === selectedWeeks) ??
    DURATION_OPTIONS[2]

  const intensityMap: Record<string, string> = {
    intensive: t('intensity.intensive'),
    standard: t('intensity.standard'),
    relaxed: t('intensity.relaxed'),
    very_relaxed: t('intensity.veryRelaxed'),
  }

  return (
    <div className="flex min-h-[60vh] items-center justify-center p-6">
      <div className="border-fl-border bg-fl-surface w-full max-w-md border">
        <div className="border-fl-border flex items-center gap-2 border-b px-6 py-4">
          <span className="text-fl-label text-fl-muted-3">●</span>
          <span className="text-fl-label text-fl-muted-2 font-mono tracking-widest uppercase">
            {t('step3')}
          </span>
        </div>

        <div className="space-y-8 p-8">
          {/* Duration */}
          <fieldset disabled={loading} className="disabled:opacity-60">
            <legend className="text-fl-hint text-fl-muted-3 mb-3 font-mono tracking-widest uppercase">
              {t('howManyWeeks', { cefr_level })}
            </legend>
            <div className="grid grid-cols-2 gap-2">
              {DURATION_OPTIONS.map((opt) => (
                <label
                  key={opt.weeks}
                  className={`cursor-pointer border px-4 py-3 text-left transition-colors ${
                    selectedWeeks === opt.weeks
                      ? 'border-fl-accent text-fl-fg bg-fl-surface-2'
                      : 'border-fl-border text-fl-muted-2 hover:border-fl-border-2 hover:text-fl-fg'
                  }`}
                >
                  <span className="flex items-center gap-2 text-sm font-semibold">
                    <input
                      type="radio"
                      name="assessment-duration"
                      value={opt.weeks}
                      checked={selectedWeeks === opt.weeks}
                      onChange={() => onSelectDuration(opt)}
                      className="accent-fl-fg"
                    />
                    {t('nWeeks', { count: opt.weeks })}
                  </span>
                  <span className="text-fl-hint text-fl-muted-2 mt-1 block">
                    {intensityMap[opt.intensity]} ·{' '}
                    {t('approxLessons', { count: opt.weeks * opt.daysPerWeek })}
                  </span>
                  <span className="text-fl-hint text-fl-muted-2 mt-0.5 block">
                    {t('daysPerWeek', { count: opt.daysPerWeek })}
                  </span>
                </label>
              ))}
            </div>
          </fieldset>

          {/* Goals */}
          <fieldset disabled={loading} className="disabled:opacity-60">
            <legend className="text-fl-hint text-fl-muted-3 mb-3 font-mono tracking-widest uppercase">
              {t('mainGoals')}
            </legend>
            <div className="flex flex-wrap gap-2">
              {GOAL_OPTIONS.map((g) => (
                <label
                  key={g.id}
                  className={`flex cursor-pointer items-center gap-2 border px-3 py-2 text-sm transition-colors ${
                    selectedGoals.includes(g.id)
                      ? 'border-fl-accent text-fl-fg bg-fl-surface-2'
                      : 'border-fl-border text-fl-muted-2 hover:border-fl-border-2 hover:text-fl-fg'
                  }`}
                >
                  <input
                    type="checkbox"
                    checked={selectedGoals.includes(g.id)}
                    onChange={() => onToggleGoal(g.id)}
                    className="accent-fl-fg"
                  />
                  {t(
                    `goals.${g.id as 'grammar' | 'vocabulary' | 'reading' | 'writing' | 'conversation' | 'listening'}`
                  )}
                </label>
              ))}
            </div>
          </fieldset>

          {/* Summary */}
          <div className="border-fl-border text-fl-label text-fl-muted-1 space-y-1 border px-4 py-3 font-mono tracking-wide">
            <p>
              {t('summaryLevel')}:{' '}
              <span className="text-fl-fg font-bold">{cefr_level}</span>
            </p>
            <p>
              {t('summaryDuration')}:{' '}
              <span className="text-fl-fg">
                {t('nWeeks', { count: selected.weeks })}
              </span>
              {' · '}
              <span className="text-fl-fg">
                {t('daysPerWeek', { count: selected.daysPerWeek })}
              </span>
            </p>
            <p>
              {t('summaryGoals')}:{' '}
              <span className="text-fl-fg">
                {selectedGoals.length > 0
                  ? selectedGoals
                      .map((g) =>
                        t(
                          `goals.${g as 'grammar' | 'vocabulary' | 'reading' | 'writing' | 'conversation' | 'listening'}`
                        )
                      )
                      .join(', ')
                  : t('noneSelected')}
              </span>
            </p>
          </div>

          {error && (
            <p role="alert" className="text-fl-error-fg text-sm">
              {error}
            </p>
          )}
          <div className="flex gap-2">
            <button
              onClick={onBack}
              disabled={loading}
              className="fl-btn-secondary flex-1"
            >
              ← {tCommon('back')}
            </button>
            <button
              onClick={onConfirm}
              disabled={loading || selectedGoals.length === 0}
              aria-busy={loading}
              className="fl-btn-primary flex-[2]"
            >
              {loading ? t('buildingPlan') : `${t('startMyPlan')} →`}
            </button>
          </div>
        </div>
      </div>
    </div>
  )
}
