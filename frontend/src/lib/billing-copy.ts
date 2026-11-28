export type BillingInterval = 'monthly' | 'yearly'

function priceInCents(price: number): number | null {
  const cents = Math.round(price * 100)
  return Number.isSafeInteger(cents) &&
    cents > 0 &&
    Math.abs(price * 100 - cents) < 0.000001
    ? cents
    : null
}

export function getAnnualDiscount(monthly: number, yearly: number) {
  const monthlyCents = priceInCents(monthly)
  const yearlyCents = priceInCents(yearly)
  if (monthlyCents === null || yearlyCents === null) return null
  if (yearlyCents === monthlyCents * 10) return 'two-months-free'
  return yearlyCents < monthlyCents * 12 ? 'discounted' : null
}

export function getYearlyPlanCta(
  monthly: number,
  yearly: number,
  label: string,
  standardLabel?: string
) {
  const discount = getAnnualDiscount(monthly, yearly)
  if (!discount && standardLabel) return { main: standardLabel, savings: null }
  const parts = label.split(' · ')
  if (parts.length < 2) return { main: label, savings: null }

  return {
    main: `${parts.slice(0, -1).join(' · ')} →`,
    savings:
      discount === 'two-months-free'
        ? (parts.at(-1)?.replace('→', '').trim() ?? null)
        : null,
  }
}
