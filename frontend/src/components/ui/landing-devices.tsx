'use client'

import { useId, useRef, useState } from 'react'
import Image from 'next/image'
import { useTranslations } from 'next-intl'
import { ArrowLeft, ArrowRight } from 'lucide-react'

const screens = [
  { file: '01-voice', label: 'nav.conversation' },
  { file: '03-chat', label: 'nav.tutor' },
  { file: '04-situations', label: 'nav.situations' },
  { file: '05-lesson', label: 'progress.lessons' },
  { file: '06-flashcards', label: 'nav.flashcards' },
  { file: '07-game', label: 'nav.games' },
  { file: '08-progress', label: 'nav.progress' },
  { file: '02-home', label: 'nav.home' },
] as const

const positions = [
  { offset: -1, style: 'translate-x-[calc(40%_-_47cqw)] -rotate-5 scale-80' },
  { offset: 0, style: 'z-10' },
  { offset: 1, style: 'translate-x-[calc(47cqw_-_40%)] rotate-5 scale-80' },
]

function wrap(index: number) {
  return (index + screens.length) % screens.length
}

export function LandingDevices() {
  const t = useTranslations()
  const carouselId = useId()
  const [active, setActive] = useState(0)
  const touchStart = useRef<{ x: number; y: number } | null>(null)

  function move(direction: -1 | 1) {
    setActive((index) => wrap(index + direction))
  }

  return (
    <div
      role="group"
      aria-label="iPhone"
      className="@container mx-auto w-full max-w-[30rem] min-w-0"
      onKeyDown={(event) => {
        if (event.altKey || event.ctrlKey || event.metaKey) return
        if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return
        event.preventDefault()
        move(event.key === 'ArrowLeft' ? -1 : 1)
      }}
    >
      <div
        id={carouselId}
        className="isolate grid touch-pan-y touch-pinch-zoom grid-cols-1 place-items-center select-none"
        onTouchStart={(event) => {
          const touch = event.touches[0]
          touchStart.current =
            event.touches.length === 1
              ? { x: touch.clientX, y: touch.clientY }
              : null
        }}
        onTouchCancel={() => {
          touchStart.current = null
        }}
        onTouchEnd={(event) => {
          const start = touchStart.current
          touchStart.current = null
          if (!start || event.touches.length) return
          const touch = event.changedTouches[0]
          const dx = touch.clientX - start.x
          const dy = touch.clientY - start.y
          if (Math.abs(dx) >= 40 && Math.abs(dx) > Math.abs(dy)) {
            move(dx < 0 ? 1 : -1)
          }
        }}
      >
        <span role="status" className="sr-only">
          {t(screens[active].label)} ({active + 1} / {screens.length})
        </span>
        {positions.map(({ offset, style }) => {
          const { file } = screens[wrap(active + offset)]
          return (
            <div
              key={file}
              className={`bg-fl-bg outline-fl-border-2 col-start-1 row-start-1 w-[min(66%,13rem)] overflow-hidden rounded-[14%/6.5%] shadow-xl ring-[1cqw] ring-black outline outline-offset-[1cqw] motion-safe:transition-transform motion-safe:duration-300 ${style}`}
            >
              {(['light', 'dark'] as const).map((theme) => (
                <Image
                  key={theme}
                  src={`/iphone/${theme}/${file}.webp`}
                  alt=""
                  width={1320}
                  height={2868}
                  sizes="(max-width: 410px) 52vw, 208px"
                  draggable={false}
                  className={`h-auto w-full ${theme === 'light' ? 'dark:hidden' : 'hidden dark:block'}`}
                />
              ))}
            </div>
          )
        })}
      </div>
      <div className="mt-6 flex items-center justify-center gap-2 sm:gap-4">
        <button
          type="button"
          className="fl-btn-icon fl-btn-secondary"
          aria-label={t('common.back')}
          aria-controls={carouselId}
          onClick={() => move(-1)}
        >
          <ArrowLeft className="size-4" aria-hidden="true" />
        </button>
        <div aria-hidden="true" className="flex items-center gap-1.5">
          {screens.map(({ file }, index) => (
            <span
              key={file}
              className={`h-1.5 rounded-full ${index === active ? 'bg-fl-accent w-5' : 'bg-fl-muted-3 w-1.5'}`}
            />
          ))}
        </div>
        <button
          type="button"
          className="fl-btn-icon fl-btn-secondary"
          aria-label={t('common.next')}
          aria-controls={carouselId}
          onClick={() => move(1)}
        >
          <ArrowRight className="size-4" aria-hidden="true" />
        </button>
      </div>
    </div>
  )
}
