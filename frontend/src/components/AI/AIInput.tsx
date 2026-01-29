import { useState } from 'react'

import { Button } from '@/components/Common/Button'

export function AIInput({ onSend }: { onSend: (text: string) => Promise<void> }) {
  const [text, setText] = useState('')

  return (
    <form
      className="flex gap-2 border-t border-slate-800 p-2"
      onSubmit={async (e) => {
        e.preventDefault()
        const v = text.trim()
        if (!v) return
        setText('')
        await onSend(v)
      }}
    >
      <input
        className="flex-1 rounded bg-slate-950 p-2 text-sm ring-1 ring-slate-800 focus:ring-indigo-500"
        placeholder="Ask AI…"
        value={text}
        onChange={(e) => setText(e.target.value)}
      />
      <Button type="submit">Send</Button>
    </form>
  )
}
