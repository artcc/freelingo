import type { Locale } from '@/lib/locales'

// A standalone document avoids the web layout, client scripts and navigation.
export function renderDocument(
  locale: Locale,
  document: 'terms' | 'privacy',
  messages: Record<string, string>
) {
  const terms = document === 'terms'
  function text(key: string) {
    const value = messages[key]
    if (!value) throw new Error(`Missing ${locale}: legal.${document}.${key}`)
    return value
      .replaceAll('&', '&amp;')
      .replaceAll('<', '&lt;')
      .replaceAll('>', '&gt;')
  }

  function list(section: number, count: number) {
    const items = Array.from(
      { length: count },
      (_, index) => `<li>${text(`s${section}i${index + 1}`)}</li>`
    )
    return `<p>${text(`s${section}Intro`)}</p><ul>${items.join('')}</ul>`
  }

  function body(section: number) {
    if (section === 2) return list(2, terms ? 4 : 10)
    if (section === 3 && !terms)
      return `${list(3, 7)}<p>${text('s3Footer')}</p>`
    const paragraph = `<p>${text(`s${section}Body`)}</p>`
    if (section === 4 && !terms)
      return `${paragraph}<p>${text('s4Profile')}</p>`
    if (section === 6 && !terms) {
      return `${paragraph}<p>${text('s6Firebase')}</p><p>${text('s6Purchases')}</p>`
    }
    return section === 3
      ? `${paragraph}<p>${text('marketingEmails')}</p>`
      : paragraph
  }

  const sections = Array.from({ length: terms ? 11 : 10 }, (_, index) => {
    const number = index + 1
    return `<section><h2>${text(`s${number}Title`)}</h2>${body(number)}</section>`
  })

  return `<!doctype html>
<html lang="${locale}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="noindex, nofollow">
  <title>${text('pageTitle')} · FreeLingo</title>
  <style>
    :root {
      color-scheme: light dark;
      --paper: #f2f6f7; --ink: #0a0a0a; --muted: #555; --rule: #d7e1e5;
      font: 106.25% system-ui, sans-serif;
      font: -apple-system-body;
    }
    @media (prefers-color-scheme: dark) {
      :root { --paper: #10191e; --ink: #f2f6f7; --muted: #b4c3ca; --rule: #29383f; }
    }
    body { margin: 0; background: var(--paper); color: var(--ink); }
    main {
      max-width: 40rem;
      margin: auto;
      padding: 1.5rem clamp(1.25rem, 5vw, 3rem) calc(3rem + env(safe-area-inset-bottom));
      line-height: 1.6;
      overflow-wrap: anywhere;
    }
    header { border-bottom: 1px solid var(--rule); padding-bottom: 1.5rem; }
    strong { font: 600 1.18rem ui-monospace, monospace; }
    h1, h2 { font-weight: 600; line-height: 1.3; text-wrap: balance; }
    h1 { margin: 1.75rem 0 0.75rem; font-size: clamp(1.6rem, 4vw, 2rem); }
    h2 { margin: 2rem 0 0.75rem; font-size: 1.2rem; }
    header p { margin: 0; font-size: 0.875rem; color: var(--muted); }
    p, ul { margin: 0.75rem 0; }
    ul { padding-inline-start: 1.35rem; }
    li + li { margin-top: 0.5rem; }
  </style>
</head>
<body>
  <main>
    <header>
      <strong>FreeLingo</strong>
      <h1>${text('pageTitle')}</h1>
      <p>${text('updated')}</p>
    </header>
    ${sections.join('\n    ')}
    ${terms ? `<p>${text('linkContact')}</p>` : ''}
  </main>
</body>
</html>`
}
