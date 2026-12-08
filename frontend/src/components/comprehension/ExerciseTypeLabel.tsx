import { useTranslations } from 'next-intl'

// Includes Listening formats documented before the current generators.
const exerciseTypes = new Set([
  'announcement',
  'article',
  'blog_post',
  'conversation',
  'debate',
  'dialogue',
  'email',
  'essay',
  'interview',
  'lecture',
  'monologue',
  'news',
  'news_report',
  'notice',
  'podcast',
  'review',
  'story',
  'voicemail',
])

export function ExerciseTypeLabel({ type }: { type: string }) {
  const t = useTranslations('comprehensionExerciseTypes')
  return exerciseTypes.has(type) ? t(type) : type.replace(/[_-]+/g, ' ')
}
