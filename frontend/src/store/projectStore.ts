import { create } from 'zustand'

import * as projectsApi from '@/services/projects'
import type { Project } from '@/types'

type ProjectState = {
  projects: Project[]
  currentProject: Project | null
  isLoading: boolean
  loadProjects: () => Promise<void>
  selectProject: (id: string) => Promise<void>
  createProject: (payload: { name: string; description?: string; language: string }) => Promise<Project>
  deleteProject: (id: string) => Promise<void>
}

export const useProjectStore = create<ProjectState>((set, get) => ({
  projects: [],
  currentProject: null,
  isLoading: false,
  loadProjects: async () => {
    set({ isLoading: true })
    try {
      const projects = await projectsApi.listProjects()
      set({ projects })
    } finally {
      set({ isLoading: false })
    }
  },
  selectProject: async (id) => {
    set({ isLoading: true })
    try {
      const project = await projectsApi.getProject(id)
      set({ currentProject: project })
    } finally {
      set({ isLoading: false })
    }
  },
  createProject: async (payload) => {
    const project = await projectsApi.createProject(payload)
    set({ projects: [project, ...get().projects] })
    return project
  },
  deleteProject: async (id) => {
    await projectsApi.deleteProject(id)
    set({ projects: get().projects.filter((p) => p.id !== id), currentProject: get().currentProject?.id === id ? null : get().currentProject })
  },
}))
