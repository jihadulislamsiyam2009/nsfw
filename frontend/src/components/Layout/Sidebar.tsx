import { Button } from '@/components/Common/Button'
import { useAIStore } from '@/store/aiStore'

export function Sidebar() {
  const { isOpen, toggle } = useAIStore()

  return (
    <aside className="flex h-full w-12 flex-col items-center gap-2 border-r border-slate-800 bg-slate-900 p-2">
      <Button variant={isOpen ? 'primary' : 'secondary'} onClick={toggle}>
        AI
      </Button>
    </aside>
  )
}
