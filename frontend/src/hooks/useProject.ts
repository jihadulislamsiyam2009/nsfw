import { useProjectStore } from '@/store/projectStore'

export function useProject() {
  const { projects, currentProject, isLoading, loadProjects, selectProject, createProject, deleteProject } =
    useProjectStore()

  return { projects, currentProject, isLoading, loadProjects, selectProject, createProject, deleteProject }
}
