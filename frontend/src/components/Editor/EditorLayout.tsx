import { useEffect, useMemo, useState } from 'react'
import { useParams } from 'react-router-dom'

import { FileTree } from './FileTree'
import { CodeEditor } from './CodeEditor'
import { Preview } from './Preview'
import { Terminal } from './Terminal'

import { Sidebar } from '@/components/Layout/Sidebar'
import { AISidebar } from '@/components/AI/AISidebar'
import { useAuth } from '@/hooks/useAuth'
import { useEditorStore } from '@/store/editorStore'
import { useProject } from '@/hooks/useProject'
import { useWebSocket } from '@/hooks/useWebSocket'

export function EditorLayout() {
  const { id } = useParams()
  const projectId = id ?? ''

  const { accessToken } = useAuth()
  const { currentProject, selectProject } = useProject()
  const { loadFiles, refreshFileList } = useEditorStore()

  const [terminalOutput, setTerminalOutput] = useState('')
  const [rightTab, setRightTab] = useState<'preview' | 'terminal'>('preview')

  useEffect(() => {
    if (!projectId) return
    selectProject(projectId).catch(() => {})
    loadFiles(projectId).catch(() => {})
  }, [projectId, selectProject, loadFiles])

  const wsParams = useMemo(() => ({
    token: accessToken,
    projectId,
    onMessage: (msg: any) => {
      if (msg.type === 'execution_output') {
        setTerminalOutput((s) => s + msg.chunk)
        setRightTab('terminal')
      }
      if (msg.type?.startsWith('file_')) {
        refreshFileList(projectId).catch(() => {})
      }
    },
  }), [accessToken, projectId, refreshFileList])

  useWebSocket(wsParams)

  return (
    <div className="flex h-full">
      <Sidebar />
      <div className="flex h-full w-64 border-r border-slate-800 bg-slate-900">
        <FileTree projectId={projectId} />
      </div>
      <div className="flex flex-1 flex-col">
        <div className="flex items-center justify-between border-b border-slate-800 bg-slate-900 px-3 py-2">
          <div className="text-xs text-slate-300">{currentProject?.name ?? 'Project'}</div>
          <div className="flex gap-2">
            <button
              className={`rounded px-2 py-1 text-xs ${rightTab === 'preview' ? 'bg-slate-800 text-white' : 'text-slate-400'}`}
              onClick={() => setRightTab('preview')}
            >
              Preview
            </button>
            <button
              className={`rounded px-2 py-1 text-xs ${rightTab === 'terminal' ? 'bg-slate-800 text-white' : 'text-slate-400'}`}
              onClick={() => setRightTab('terminal')}
            >
              Terminal
            </button>
          </div>
        </div>
        <div className="flex flex-1 overflow-hidden">
          <div className="flex-1 overflow-hidden">
            <CodeEditor />
          </div>
          <div className="w-[40%] min-w-[320px] border-l border-slate-800">
            <div className="h-full">{rightTab === 'preview' ? <Preview /> : <Terminal output={terminalOutput} />}</div>
          </div>
        </div>
      </div>
      <AISidebar projectId={projectId} />
    </div>
  )
}
