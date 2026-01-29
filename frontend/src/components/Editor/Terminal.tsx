export function Terminal({ output }: { output: string }) {
  return (
    <div className="h-full overflow-auto bg-black p-3 font-mono text-xs text-slate-200">
      <pre className="whitespace-pre-wrap">{output || 'Execution output will appear here.'}</pre>
    </div>
  )
}
