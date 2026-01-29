import { Link } from 'react-router-dom'

import { Button } from '@/components/Common/Button'
import { useAuth } from '@/hooks/useAuth'
import { useEditorStore } from '@/store/editorStore'

export function Header() {
  const { user, logout } = useAuth()
  const { activeFileId, dirtyFileIds, saveFile } = useEditorStore()

  const canSave = activeFileId ? Boolean(dirtyFileIds[activeFileId]) : false

  return (
    <header className="flex h-12 items-center justify-between border-b border-slate-800 bg-slate-900 px-4">
      <div className="flex items-center gap-4">
        <Link to="/" className="text-sm font-semibold">
          Web IDE
        </Link>
        {canSave && (
          <Button
            variant="secondary"
            onClick={() => {
              if (!activeFileId) return
              saveFile(activeFileId).catch(() => {})
            }}
          >
            Save
          </Button>
        )}
      </div>
      <div className="flex items-center gap-3">
        {user && <div className="text-xs text-slate-300">{user.email}</div>}
        <Button
          variant="secondary"
          onClick={() => {
            logout().catch(() => {})
          }}
        >
          Logout
        </Button>
      </div>
    </header>
  )
}
