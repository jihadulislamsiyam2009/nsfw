import { useEffect, useMemo, useRef } from 'react'

import { connectWebSocket, type WSMessage } from '@/services/websocket'

export function useWebSocket(params: {
  token: string | null
  projectId?: string
  onMessage?: (msg: WSMessage) => void
}) {
  const wsRef = useRef<WebSocket | null>(null)

  const key = useMemo(() => `${params.token ?? 'none'}:${params.projectId ?? 'none'}`, [params.token, params.projectId])

  useEffect(() => {
    if (!params.token) return

    const ws = connectWebSocket({ token: params.token, projectId: params.projectId })
    wsRef.current = ws

    ws.onmessage = (event) => {
      try {
        const msg = JSON.parse(event.data) as WSMessage
        params.onMessage?.(msg)
      } catch {
        // ignore
      }
    }

    return () => {
      ws.close()
      wsRef.current = null
    }
  }, [key])

  return { ws: wsRef.current }
}
