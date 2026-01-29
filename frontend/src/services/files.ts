import { api } from './api'

import type { FileItem } from '@/types'

export async function listFiles(projectId: string) {
  const res = await api.get<FileItem[]>(`/projects/${projectId}/files`)
  return res.data
}

export async function getFile(fileId: string) {
  const res = await api.get<FileItem>(`/files/${fileId}`)
  return res.data
}

export async function createFile(projectId: string, payload: { path: string; language?: string }) {
  const res = await api.post<FileItem>(`/projects/${projectId}/files`, payload)
  return res.data
}

export async function updateFile(fileId: string, payload: { content: string }) {
  const res = await api.put<FileItem>(`/files/${fileId}`, payload)
  return res.data
}

export async function deleteFile(fileId: string) {
  await api.delete(`/files/${fileId}`)
}

export async function renameFile(fileId: string, newPath: string) {
  const res = await api.post<FileItem>(`/files/${fileId}/rename`, { new_path: newPath })
  return res.data
}

export async function moveFile(fileId: string, newPath: string) {
  const res = await api.post<FileItem>(`/files/${fileId}/move`, { new_path: newPath })
  return res.data
}
