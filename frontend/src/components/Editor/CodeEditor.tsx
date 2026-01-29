import MonacoEditor from '@monaco-editor/react'

import { useEditorStore } from '@/store/editorStore'

function languageFromPath(path: string) {
  const ext = path.split('.').pop()?.toLowerCase()
  if (!ext) return 'plaintext'
  if (ext === 'py') return 'python'
  if (ext === 'js') return 'javascript'
  if (ext === 'ts') return 'typescript'
  if (ext === 'tsx') return 'typescript'
  if (ext === 'json') return 'json'
  if (ext === 'html') return 'html'
  if (ext === 'css') return 'css'
  if (ext === 'md') return 'markdown'
  return 'plaintext'
}

export function CodeEditor() {
  const { files, activeFileId, fileContentById, updateActiveFileContent } = useEditorStore()
  const active = files.find((f) => f.id === activeFileId) ?? null

  if (!active) {
    return <div className="flex h-full items-center justify-center text-sm text-slate-400">Open a file</div>
  }

  const value = fileContentById[active.id] ?? ''

  return (
    <MonacoEditor
      height="100%"
      theme="vs-dark"
      language={languageFromPath(active.path)}
      value={value}
      onChange={(v) => updateActiveFileContent(v ?? '')}
      options={{
        minimap: { enabled: false },
        fontSize: 13,
        wordWrap: 'on',
        automaticLayout: true,
      }}
    />
  )
}
