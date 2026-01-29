import { useMemo } from 'react'

import { Button } from '@/components/Common/Button'
import type { FileItem } from '@/types'
import { useEditorStore } from '@/store/editorStore'

type TreeNode = {
  name: string
  path: string
  children: TreeNode[]
  file: FileItem | null
}

function buildTree(files: FileItem[]): TreeNode {
  const root: TreeNode = { name: '', path: '', children: [], file: null }

  for (const f of files) {
    const parts = f.path.split('/').filter(Boolean)
    let current = root
    for (let i = 0; i < parts.length; i++) {
      const name = parts[i]
      const path = parts.slice(0, i + 1).join('/')
      let child = current.children.find((c) => c.name === name)
      if (!child) {
        child = { name, path, children: [], file: null }
        current.children.push(child)
        current.children.sort((a, b) => a.name.localeCompare(b.name))
      }
      current = child
      if (i === parts.length - 1) current.file = f
    }
  }

  return root
}

function Node({ node, depth, onOpen }: { node: TreeNode; depth: number; onOpen: (f: FileItem) => void }) {
  const { deleteFile } = useEditorStore()
  const padding = { paddingLeft: `${depth * 12}px` }

  if (node.file) {
    return (
      <div className="group flex items-center justify-between gap-2 py-1" style={padding}>
        <button
          className="flex-1 truncate text-left text-xs text-slate-200 hover:text-white"
          onClick={() => onOpen(node.file!)}
        >
          {node.name}
        </button>
        <button
          className="hidden text-xs text-slate-500 hover:text-red-400 group-hover:block"
          onClick={() => {
            if (!confirm(`Delete ${node.file!.path}?`)) return
            deleteFile(node.file!.id).catch(() => {})
          }}
        >
          del
        </button>
      </div>
    )
  }

  return (
    <div>
      <div className="py-1 text-xs text-slate-400" style={padding}>
        {node.name}
      </div>
      {node.children.map((c) => (
        <Node key={c.path} node={c} depth={depth + 1} onOpen={onOpen} />
      ))}
    </div>
  )
}

export function FileTree({ projectId }: { projectId: string }) {
  const { files, openFile, createFile } = useEditorStore()

  const tree = useMemo(() => buildTree(files), [files])

  return (
    <div className="flex h-full flex-col">
      <div className="flex items-center justify-between border-b border-slate-800 p-2">
        <div className="text-xs font-semibold text-slate-200">Files</div>
        <Button
          variant="secondary"
          onClick={() => {
            const path = prompt('New file path (e.g. src/main.py):')
            if (!path) return
            createFile(projectId, path)
              .then((f) => openFile(f))
              .catch((e) => alert(e?.response?.data?.detail ?? 'Failed to create file'))
          }}
        >
          +
        </Button>
      </div>
      <div className="flex-1 overflow-auto p-2">
        {tree.children.map((c) => (
          <Node key={c.path} node={c} depth={0} onOpen={(f) => openFile(f)} />
        ))}
        {files.length === 0 && <div className="text-xs text-slate-500">No files</div>}
      </div>
    </div>
  )
}
