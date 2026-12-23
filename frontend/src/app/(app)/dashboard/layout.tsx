import type { ReactNode } from 'react'
import { getSmartAppBannerMetadata } from '@/lib/seo'

export async function generateMetadata() {
  return getSmartAppBannerMetadata()
}

export default function DashboardLayout({ children }: { children: ReactNode }) {
  return children
}
