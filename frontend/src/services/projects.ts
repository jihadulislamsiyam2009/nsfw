import { api } from './api'

import type { Project } from '@/types'

export async function listProjects() {
  const res = await api.get<Project[]>('/projects')
  return res.data
}

export async function createProject(payload: {
  name: string
  description?: string
  language: string
}) {
  const res = await api.post<Project>('/projects', payload)
  return res.data
}

export async function getProject(id: string) {
  const res = await api.get<Project>(`/projects/${id}`)
  return res.data
}

export async function updateProject(id: string, payload: Partial<Project>) {
  const res = await api.put<Project>(`/projects/${id}`, payload)
  return res.data
}

export async function deleteProject(id: string) {
  await api.delete(`/projects/${id}`)
}
