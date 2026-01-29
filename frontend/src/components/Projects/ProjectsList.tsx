import { useEffect, useState } from 'react'

import { ProjectCard } from './ProjectCard'
import { CreateProjectModal } from './CreateProjectModal'

import { Button } from '@/components/Common/Button'
import { Loading } from '@/components/Common/Loading'
import { useProject } from '@/hooks/useProject'

export function ProjectsList() {
  const { projects, isLoading, loadProjects, createProject, deleteProject } = useProject()
  const [isCreateOpen, setIsCreateOpen] = useState(false)

  useEffect(() => {
    loadProjects().catch(() => {})
  }, [loadProjects])

  return (
    <div className="space-y-4">
      <div className="flex items-center justify-between">
        <h1 className="text-lg font-semibold">Projects</h1>
        <Button onClick={() => setIsCreateOpen(true)}>New project</Button>
      </div>

      <CreateProjectModal
        isOpen={isCreateOpen}
        onClose={() => setIsCreateOpen(false)}
        onCreate={async (payload) => {
          await createProject(payload)
        }}
      />

      {isLoading && <Loading />}

      <div className="grid grid-cols-1 gap-3 md:grid-cols-2">
        {projects.map((p) => (
          <ProjectCard
            key={p.id}
            project={p}
            onDelete={() => {
              if (!confirm(`Delete project "${p.name}"?`)) return
              deleteProject(p.id).catch(() => {})
            }}
          />
        ))}
      </div>

      {!isLoading && projects.length === 0 && (
        <div className="text-sm text-slate-400">No projects yet. Create your first one.</div>
      )}
    </div>
  )
}
