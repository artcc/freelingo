import { render, screen } from '@testing-library/react'
import { describe, expect, it } from 'vitest'
import { TargetLanguageText } from '@/components/TargetLanguageText'

describe('TargetLanguageText', () => {
  it('preserves Modern Greek spelling, stress and punctuation', () => {
    const text = 'Πού είναι το καΐκι της Μαΐας;'
    render(<TargetLanguageText languageCode="el-GR">{text}</TargetLanguageText>)
    const content = screen.getByText(text)
    expect(content).toHaveAttribute('lang', 'el-GR')
    expect(content).toHaveClass('font-target-greek', 'leading-relaxed')
    expect(content.children).toHaveLength(0)
  })

  it.each([
    ['sk-SK', 'Kôň stojí pri vŕbe neďaleko lúky.'],
    ['sl-SI', 'Živjo! Se učiš slovenščine?'],
    ['et-EE', 'Tere! Täna öösel on õues üsna külm.'],
  ])('preserves diacritics and Latin typography for %s', (code, text) => {
    render(<TargetLanguageText languageCode={code}>{text}</TargetLanguageText>)
    const content = screen.getByText(text)
    expect(content).toHaveAttribute('lang', code)
    expect(content).toHaveClass('font-target-latin', 'leading-relaxed')
    expect(content.children).toHaveLength(0)
  })

  it.each([
    ['ru-RU', 'Привет! Всё хорошо́.'],
    ['bg-BG', 'Здравей! Къде е къщата ѝ?'],
  ])('preserves Cyrillic text without romanization for %s', (code, text) => {
    const { container } = render(
      <TargetLanguageText languageCode={code}>{text}</TargetLanguageText>
    )

    const content = screen.getByText(text)
    expect(content).toHaveAttribute('lang', code)
    expect(content).toHaveClass('font-target-cyrillic', 'leading-relaxed')
    expect(content.children).toHaveLength(0)
    expect(container.textContent).toBe(text)
  })

  it('renders optional support only when explicitly supplied', () => {
    render(
      <TargetLanguageText languageCode="ru-RU" translation="Hello!">
        Привет!
      </TargetLanguageText>
    )

    expect(screen.getByText('Привет!')).toHaveAttribute('lang', 'ru-RU')
    expect(screen.getByText('Hello!')).toBeInTheDocument()
  })
})
