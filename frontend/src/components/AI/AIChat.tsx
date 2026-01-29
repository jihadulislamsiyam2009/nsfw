import { useEffect, useRef } from 'react'

import { classNames } from '@/utils/helpers'
import { useAIStore } from '@/store/aiStore'

export function AIChat() {
  const { messages } = useAIStore()
  const ref = useRef<HTMLDivElement | null>(null)

  useEffect(() => {
    ref.current?.scrollTo({ top: ref.current.scrollHeight })
  }, [messages.length])

  return (
    <div ref={ref} className="flex-1 overflow-auto p-2">
      {messages.map((m) => (
        <div
          key={m.id}
          className={classNames(
            'mb-2 rounded p-2 text-sm',
            m.role === 'user' ? 'bg-indigo-900/30' : 'bg-slate-800',
          )}
        >
          <div className="text-xs uppercase tracking-wide text-slate-400">{m.role}</div>
          <div className="whitespace-pre-wrap text-slate-200">{m.content}</div>
        </div>
      ))}
      {messages.length === 0 && <div className="text-sm text-slate-500">AI chat will appear here.</div>}
    </div>
  )
}
