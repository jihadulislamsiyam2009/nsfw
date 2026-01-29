import { ProjectsList } from '@/components/Projects/ProjectsList'

export function Dashboard() {
  return (
    <div className="h-full overflow-auto p-6">
      <ProjectsList />
    </div>
  )
}
