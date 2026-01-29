import { WS_URL } from '@/utils/constants'

export type WSMessage =
  | { type: 'file_updated'; projectId: string; fileId: string; path: string }
  | { type: 'file_deleted'; projectId: string; fileId: string; path: string }
  | { type: 'file_created'; projectId: string; fileId: string; path: string }
  | { type: 'execution_output'; projectId: string; executionId: string; chunk: string }

export function connectWebSocket(params: { token: string; projectId?: string }) {
  const base = WS_URL ?? 'ws://localhost:8000'
  const url = new URL(base)
  url.protocol = url.protocol.replace('http', 'ws')
  url.pathname = '/ws'
  url.searchParams.set('token', params.token)
  if (params.projectId) url.searchParams.set('projectId', params.projectId)

  return new WebSocket(url.toString())
}
