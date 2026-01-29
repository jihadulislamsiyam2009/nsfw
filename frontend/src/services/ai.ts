import { api } from './api'

import type { AIMessage } from '@/types'

export async function chat(projectId: string, message: string) {
  const res = await api.post<{ message: AIMessage }>('/ai/chat', { project_id: projectId, message })
  return res.data
}
