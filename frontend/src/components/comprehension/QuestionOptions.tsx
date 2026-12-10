import { useId } from 'react'
import { TargetLanguageText } from '@/components/TargetLanguageText'
import type { Question } from '@/types/api'

interface QuestionOptionsProps {
  question: Question
  targetLanguage: string
  answer?: string
  disabled: boolean
  onSelect: (answer: string) => void
  onSelectText: () => void
}

export function QuestionOptions({
  question,
  targetLanguage,
  answer,
  disabled,
  onSelect,
  onSelectText,
}: QuestionOptionsProps) {
  const name = useId()

  return (
    <div className="border-fl-border bg-fl-surface border p-4">
      <TargetLanguageText
        as="p"
        id={name}
        languageCode={targetLanguage}
        onPointerUp={onSelectText}
        className="text-fl-fg word-selectable mb-3 cursor-text select-text"
      >
        {question.index + 1}. {question.question}
      </TargetLanguageText>
      <div role="radiogroup" aria-labelledby={name} className="space-y-2">
        {Object.entries(question.options).map(([key, text]) => (
          <label
            key={key}
            className={`flex cursor-pointer items-baseline gap-2 border px-3 py-2 has-disabled:cursor-default ${
              answer === key
                ? 'border-fl-accent bg-fl-surface-2 text-fl-fg'
                : 'border-fl-border text-fl-muted-1 has-enabled:hover:border-fl-border-2 has-enabled:hover:text-fl-fg'
            }`}
          >
            <input
              type="radio"
              name={name}
              value={key}
              checked={answer === key}
              disabled={disabled}
              onChange={() => onSelect(key)}
              className="accent-fl-fg shrink-0"
            />
            <span className="text-fl-label font-mono font-bold">{key}.</span>
            <TargetLanguageText languageCode={targetLanguage}>
              {text}
            </TargetLanguageText>
          </label>
        ))}
      </div>
    </div>
  )
}
