import { useAIStore } from '@/store/aiStore'
import { AIChat } from './AIChat'
import { AIInput } from './AIInput'
import { Button } from '@/components/Common/Button'

export function AISidebar({ projectId }: { projectId: string }) {
  const { isOpen, toggle, addMessage, clear } = useAIStore()

  if (!isOpen) return null

  return (
    <aside className="flex h-full w-80 flex-col border-l border-slate-800 bg-slate-900">
      <div className="flex items-center justify-between border-b border-slate-800 p-2">
        <div className="text-xs font-semibold text-slate-200">AI</div>
        <div className="flex gap-2">
          <Button variant="secondary" onClick={clear}>
            Clear
          </Button>
          <Button variant="secondary" onClick={toggle}>
            Close
          </Button>
        </div>
      </div>
      <AIChat />
      <AIInput
        onSend={async (text) => {
          addMessage({ role: 'user', content: text })
          addMessage({ role: 'assistant', content: `AI integration placeholder for project ${projectId}.` })
        }}
      />
    </aside>
  )
}
