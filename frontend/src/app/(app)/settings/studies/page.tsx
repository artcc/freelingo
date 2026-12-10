'use client'

import { Suspense, useEffect } from 'react'
import { useTranslations } from 'next-intl'
import { ConversationSection } from '@/components/settings/ConversationSection'
import { SettingsSections } from '@/components/settings/SettingsSections'
import { StudyLanguagesSection } from '@/components/settings/StudyLanguagesSection'
import { UsageLimitsSection } from '@/components/settings/UsageLimitsSection'
import { VoiceSection } from '@/components/settings/VoiceSection'
import { PageLoading } from '@/components/ui/page-loading'
import { hasSelectableVoice } from '@/lib/tts-voice'
import { useConfigStore } from '@/store/config'

export default function StudiesPage() {
  const t = useTranslations('settings')
  const languages = useTranslations('languages')
  const showVoice = useConfigStore(
    (s) => s.loaded && hasSelectableVoice(s.ttsProvider)
  )
  const languagesTitle = languages('myLanguages')
  const timingTitle = t('cardConversationTiming')
  const voiceTitle = t('cardTutorVoice')
  const usageTitle = t('cardCurrentUsage')

  // The provider configuration can arrive after the initial fragment navigation.
  useEffect(() => {
    if (showVoice && window.location.hash === '#voice') {
      document.getElementById('voice')?.scrollIntoView()
    }
  }, [showVoice])

  return (
    <SettingsSections
      sections={[
        {
          id: 'languages',
          title: languagesTitle,
          content: (
            <>
              <h2 className="text-fl-fg text-base font-semibold">
                {languagesTitle}
              </h2>
              <Suspense fallback={<PageLoading fullScreen={false} />}>
                <StudyLanguagesSection />
              </Suspense>
            </>
          ),
        },
        {
          id: 'conversation',
          title: timingTitle,
          content: <ConversationSection title={timingTitle} />,
        },
        ...(showVoice
          ? [
              {
                id: 'voice',
                title: voiceTitle,
                content: <VoiceSection title={voiceTitle} />,
              },
            ]
          : []),
        {
          id: 'usage',
          title: usageTitle,
          content: <UsageLimitsSection title={usageTitle} />,
        },
      ]}
    />
  )
}
