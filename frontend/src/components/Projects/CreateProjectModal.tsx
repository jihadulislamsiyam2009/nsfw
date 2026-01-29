import { useState } from 'react'

import { Modal } from '@/components/Common/Modal'
import { Button } from '@/components/Common/Button'

export function CreateProjectModal({
  isOpen,
  onClose,
  onCreate,
}: {
  isOpen: boolean
  onClose: () => void
  onCreate: (payload: { name: string; description?: string; language: string }) => Promise<void>
}) {
  const [name, setName] = useState('')
  const [description, setDescription] = useState('')
  const [language, setLanguage] = useState('python')
  const [error, setError] = useState<string | null>(null)

  return (
    <Modal
      title="Create project"
      isOpen={isOpen}
      onClose={() => {
        setError(null)
        onClose()
      }}
    >
      <form
        className="space-y-3"
        onSubmit={async (e) => {
          e.preventDefault()
          setError(null)
          try {
            await onCreate({ name, description: description || undefined, language })
            setName('')
            setDescription('')
            setLanguage('python')
            onClose()
          } catch (err: any) {
            setError(err?.response?.data?.detail ?? 'Failed to create project')
          }
        }}
      >
        <div>
          <label className="text-xs text-slate-300">Name</label>
          <input
            className="mt-1 w-full rounded bg-slate-950 p-2 text-sm ring-1 ring-slate-800 focus:ring-indigo-500"
            value={name}
            onChange={(e) => setName(e.target.value)}
            required
          />
        </div>
        <div>
          <label className="text-xs text-slate-300">Description</label>
          <input
            className="mt-1 w-full rounded bg-slate-950 p-2 text-sm ring-1 ring-slate-800 focus:ring-indigo-500"
            value={description}
            onChange={(e) => setDescription(e.target.value)}
          />
        </div>
        <div>
          <label className="text-xs text-slate-300">Language</label>
          <select
            className="mt-1 w-full rounded bg-slate-950 p-2 text-sm ring-1 ring-slate-800 focus:ring-indigo-500"
            value={language}
            onChange={(e) => setLanguage(e.target.value)}
          >
            <option value="python">python</option>
            <option value="javascript">javascript</option>
            <option value="typescript">typescript</option>
            <option value="html">html</option>
          </select>
        </div>

        {error && <div className="text-sm text-red-400">{error}</div>}

        <div className="flex justify-end gap-2">
          <Button type="button" variant="secondary" onClick={onClose}>
            Cancel
          </Button>
          <Button type="submit">Create</Button>
        </div>
      </form>
    </Modal>
  )
}
