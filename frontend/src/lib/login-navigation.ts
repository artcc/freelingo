const accountPath = '/settings/account'
export const accountPrivacyHref = `${accountPath}#privacy`

function accountHash(hash: string) {
  return hash === '#privacy' || hash === '#memories' ? hash : ''
}

export function loginHrefForPage(pathname: string, hash = '') {
  // HTTP requests omit the fragment; the browser inherits it on redirect.
  return pathname === accountPath
    ? `/login?from=account${accountHash(hash)}`
    : '/login'
}

export function loginReturnHref(
  from: string | null,
  hash: string,
  needsOnboarding: boolean
) {
  const destination =
    from === 'account' ? `${accountPath}${accountHash(hash)}` : '/dashboard'
  return needsOnboarding && destination !== accountPrivacyHref
    ? '/onboarding'
    : destination
}
