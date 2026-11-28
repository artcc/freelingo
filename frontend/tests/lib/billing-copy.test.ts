import { describe, expect, it } from 'vitest'
import { getAnnualDiscount, getYearlyPlanCta } from '@/lib/billing-copy'

describe('annual savings claims', () => {
  it.each([
    [4.99, 59.88, null],
    [4.99, 59.87, 'discounted'],
    [4.99, 49.9, 'two-months-free'],
    [4.999, 49.9, null],
    [Infinity, 1, null],
  ] as const)(
    'compares %s per month and %s per year in cents',
    (monthly, yearly, discount) => {
      expect(getAnnualDiscount(monthly, yearly)).toBe(discount)
    }
  )

  it.each([
    [4.99, 49.9],
    [9.99, 99.9],
    [10, 100],
  ])('recognizes exactly two free months for %s / %s', (monthly, yearly) => {
    expect(getAnnualDiscount(monthly, yearly)).toBe('two-months-free')
  })

  it.each([
    [0, 0],
    [-10, -100],
    [10, 120],
    [10, 90],
    [10, 99.99],
    [10, 100.01],
    [4.999, 49.99],
    [Number.NaN, 100],
    [10, Number.POSITIVE_INFINITY],
    [Number.MAX_VALUE, Number.MAX_VALUE],
  ])('omits an unsupported claim for %s / %s', (monthly, yearly) => {
    expect(getAnnualDiscount(monthly, yearly)).not.toBe('two-months-free')
  })

  it('preserves the annual price while omitting an unsupported savings label', () => {
    expect(
      getYearlyPlanCta(
        10,
        120,
        'Best value · €120/year · 2 months free →',
        'Annual · €120/year →'
      )
    ).toEqual({ main: 'Annual · €120/year →', savings: null })
    expect(
      getYearlyPlanCta(10, 120, 'Free trial, then €120/year · 2 months free')
    ).toEqual({ main: 'Free trial, then €120/year →', savings: null })
  })

  it('retains a supported savings label and handles an unsplit label', () => {
    expect(
      getYearlyPlanCta(10, 100, 'Best value · €100/year · 2 months free →')
    ).toEqual({ main: 'Best value · €100/year →', savings: '2 months free' })
    expect(getYearlyPlanCta(10, 110, 'Annual plan')).toEqual({
      main: 'Annual plan',
      savings: null,
    })
  })
})
