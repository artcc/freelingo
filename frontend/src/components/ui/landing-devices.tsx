import Image from 'next/image'
import { Mic, Sparkles } from 'lucide-react'

const waveform = [12, 24, 42, 28, 62, 86, 48, 100, 72, 36, 58, 42, 24, 16, 10]

export function LandingDevices() {
  return (
    <div
      aria-hidden="true"
      className="@container relative isolate mx-auto aspect-[3/2] w-full max-w-[408px] select-none"
    >
      <div className="bg-fl-bg ring-fl-accent/50 absolute top-[6%] left-[3%] flex aspect-[4/3] w-[78%] -rotate-4 items-center justify-center overflow-hidden rounded-[5cqw] border-[2cqw] border-black shadow-xl ring-1">
        <div className="bg-fl-accent/10 ring-fl-accent/20 relative aspect-square h-[82%] -translate-x-[6%] rounded-full ring-1">
          <Image
            src="/logo.png"
            alt=""
            width={192}
            height={192}
            className="size-full rotate-4 object-contain"
          />
          <Sparkles className="text-fl-accent absolute top-[12%] left-[3%] size-[13%]" />
        </div>
      </div>

      <div className="bg-fl-accent text-fl-accent-fg ring-fl-accent/50 absolute right-[3%] bottom-[3%] flex aspect-[1/2] w-[27%] rotate-6 flex-col items-center justify-center gap-[4cqw] rounded-[5cqw] border-[1.4cqw] border-black shadow-xl ring-1">
        <Mic className="size-[8cqw]" strokeWidth={1.75} />
        <div className="flex h-[10cqw] w-4/5 items-center justify-between">
          {waveform.map((height, index) => (
            <span
              key={index}
              className="w-[4%] rounded-full bg-current motion-safe:animate-[voice-wave_1.2s_ease-in-out_infinite]"
              style={{
                height: `${height}%`,
                animationDelay: `${-index * 130}ms`,
              }}
            />
          ))}
        </div>
      </div>
    </div>
  )
}
