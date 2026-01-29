import { Link } from 'react-router-dom'

import type { Project } from '@/types'
import { Button } from '@/components/Common/Button'

export function ProjectCard({ project, onDelete }: { project: Project; onDelete: () => void }) {
  return (
    <div className="rounded border border-slate-800 bg-slate-900 p-4">
      <div className="flex items-start justify-between gap-4">
        <div>
          <div className="text-sm font-semibold">{project.name}</div>
          {project.description && <div className="mt-1 text-xs text-slate-400">{project.description}</div>}
          <div className="mt-2 text-xs text-slate-500">{project.language}</div>
        </div>
        <div className="flex gap-2">
          <Link to={`/projects/${project.id}`}>
            <Button variant="secondary">Open</Button>
          </Link>
          <Button variant="danger" onClick={onDelete}>
            Delete
          </Button>
        </div>
      </div>
    </div>
  )
}
