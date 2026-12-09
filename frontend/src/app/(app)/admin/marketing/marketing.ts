import { NATIVE_LANGUAGES } from '@/lib/locales'

export type Language = (typeof NATIVE_LANGUAGES)[number]
export type Message = { subject: string; body: string }
export type Translations = Record<Language, Message>
export type Audience = {
  opted_in: number
  total: number
  email_enabled: boolean
}
export type Lot = {
  total: number
  accepted: number
  failed: number
  status: 'pending' | 'sending' | 'sent' | 'stopped'
}
export type Campaign = {
  id: string
  lots: Partial<Record<Language, Lot>>
  running: boolean
  stopped: boolean
}

export type RequestMarketing = (
  path: string,
  method?: 'GET' | 'POST' | 'DELETE',
  payload?: object
) => Promise<unknown>

export const subjectLimit = 160
export const bodyLimit = 5000

export function limitText(value: string, limit: number) {
  return Array.from(value).slice(0, limit).join('')
}

export function record(value: unknown): value is Record<string, unknown> {
  return value !== null && typeof value === 'object' && !Array.isArray(value)
}

function count(value: unknown): value is number {
  return typeof value === 'number' && Number.isSafeInteger(value) && value >= 0
}

export function isAudience(value: unknown): value is Audience {
  return (
    record(value) &&
    count(value.opted_in) &&
    count(value.total) &&
    typeof value.email_enabled === 'boolean'
  )
}

export function validMessage(value: unknown): value is Message {
  return (
    record(value) &&
    typeof value.subject === 'string' &&
    value.subject.trim().length > 0 &&
    [...value.subject].every(
      (char) => !'\n\r\v\f\x1c\x1d\x1e\x85\u2028\u2029'.includes(char)
    ) &&
    [...value.subject].length <= subjectLimit &&
    typeof value.body === 'string' &&
    value.body.trim().length > 0 &&
    [...value.body].length <= bodyLimit
  )
}

export function complete(value: unknown): value is Translations {
  return (
    record(value) &&
    Object.keys(value).length === NATIVE_LANGUAGES.length &&
    NATIVE_LANGUAGES.every((language) => validMessage(value[language]))
  )
}

export function readCampaign(value: unknown, expectedId?: string): Campaign {
  if (
    !record(value) ||
    !(typeof value.id === 'string' || count(value.id)) ||
    !/^[a-zA-Z0-9_-]+$/.test(String(value.id)) ||
    (expectedId !== undefined && String(value.id) !== expectedId) ||
    typeof value.running !== 'boolean' ||
    typeof value.stopped !== 'boolean' ||
    !record(value.lots)
  ) {
    throw new Error('Invalid campaign')
  }
  const lots: Campaign['lots'] = {}
  for (const language of NATIVE_LANGUAGES) {
    const lot = value.lots[language]
    if (lot === undefined) continue
    if (
      !record(lot) ||
      !count(lot.total) ||
      !count(lot.accepted) ||
      !count(lot.failed) ||
      !['pending', 'sending', 'sent', 'stopped'].includes(String(lot.status))
    ) {
      throw new Error('Invalid campaign lot')
    }
    lots[language] = {
      total: lot.total,
      accepted: lot.accepted,
      failed: lot.failed,
      status: lot.status as Lot['status'],
    }
  }
  return {
    id: String(value.id),
    lots,
    running: value.running,
    stopped: value.stopped,
  }
}

export class MarketingRequestError extends Error {
  constructor(readonly status: number) {
    super(`Marketing request failed: ${status}`)
  }
}
