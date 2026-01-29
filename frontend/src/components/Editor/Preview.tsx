import { useMemo } from 'react'

import { useEditorStore } from '@/store/editorStore'

export function Preview() {
  const { files, fileContentById } = useEditorStore()

  const htmlFile = useMemo(() => files.find((f) => f.path.endsWith('.html')) ?? null, [files])

  const srcDoc = htmlFile ? fileContentById[htmlFile.id] ?? '' : ''

  if (!htmlFile) {
    return <div className="flex h-full items-center justify-center text-sm text-slate-400">No .html file to preview</div>
  }

  return <iframe title="preview" className="h-full w-full bg-white" sandbox="allow-scripts" srcDoc={srcDoc} />
}
