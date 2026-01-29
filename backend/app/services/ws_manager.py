from __future__ import annotations

from collections import defaultdict

import anyio
from fastapi import WebSocket


class WSManager:
    def __init__(self) -> None:
        self._lock = anyio.Lock()
        self._connections: dict[str, set[WebSocket]] = defaultdict(set)

    async def connect(self, project_id: str, websocket: WebSocket) -> None:
        await websocket.accept()
        async with self._lock:
            self._connections[project_id].add(websocket)

    async def disconnect(self, project_id: str, websocket: WebSocket) -> None:
        async with self._lock:
            if project_id in self._connections:
                self._connections[project_id].discard(websocket)
                if not self._connections[project_id]:
                    self._connections.pop(project_id, None)

    async def broadcast(self, project_id: str, message: dict) -> None:
        async with self._lock:
            sockets = list(self._connections.get(project_id, set()))

        for ws in sockets:
            try:
                await ws.send_json(message)
            except Exception:
                try:
                    await ws.close()
                except Exception:
                    pass


ws_manager = WSManager()
