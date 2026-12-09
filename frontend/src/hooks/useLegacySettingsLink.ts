'use client'

import { useEffect } from 'react'
import { useRouter } from 'next/navigation'

// Fragments in old bookmarks only reach the browser.
export function useLegacySettingsLink(
  destinations: ReadonlyMap<string, string>,
  fallback?: string
) {
  const router = useRouter()
  useEffect(() => {
    function redirectLegacyLink() {
      const { hash, origin, search } = window.location
      const destination = destinations.get(hash) ?? fallback
      if (destination) {
        const url = new URL(destination, origin)
        router.replace(`${url.pathname}${search}${url.hash}`)
      }
    }
    redirectLegacyLink()
    window.addEventListener('hashchange', redirectLegacyLink)
    return () => window.removeEventListener('hashchange', redirectLegacyLink)
  }, [router, destinations, fallback])
}
