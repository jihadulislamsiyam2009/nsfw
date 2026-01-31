"""
WebSocket Connection Manager
"""
from typing import Dict, List
from fastapi import WebSocket
import json
import asyncio
from datetime import datetime


class ConnectionManager:
    def __init__(self):
        self.active_connections: Dict[str, List[WebSocket]] = {}
        self.user_last_seen: Dict[str, datetime] = {}
    
    async def connect(self, user_id: str, websocket: WebSocket):
        await websocket.accept()
        
        if user_id not in self.active_connections:
            self.active_connections[user_id] = []
        
        self.active_connections[user_id].append(websocket)
        self.user_last_seen[user_id] = datetime.utcnow()
        
        await self.send_personal_message({
            "event": "connected",
            "data": {
                "message": "WebSocket connected successfully",
                "timestamp": datetime.utcnow().isoformat()
            }
        }, user_id)
    
    def disconnect(self, user_id: str, websocket: WebSocket):
        if user_id in self.active_connections:
            if websocket in self.active_connections[user_id]:
                self.active_connections[user_id].remove(websocket)
            
            if not self.active_connections[user_id]:
                del self.active_connections[user_id]
                if user_id in self.user_last_seen:
                    del self.user_last_seen[user_id]
    
    async def send_personal_message(self, message: dict, user_id: str):
        if user_id in self.active_connections:
            disconnected_connections = []
            
            for connection in self.active_connections[user_id]:
                try:
                    await connection.send_json(message)
                except:
                    disconnected_connections.append(connection)
            
            for connection in disconnected_connections:
                self.disconnect(user_id, connection)
    
    async def broadcast(self, message: dict):
        disconnected_users = []
        
        for user_id in list(self.active_connections.keys()):
            success = await self._send_to_user_safe(message, user_id)
            if not success:
                disconnected_users.append(user_id)
        
        for user_id in disconnected_users:
            if user_id in self.active_connections:
                del self.active_connections[user_id]
    
    async def _send_to_user_safe(self, message: dict, user_id: str) -> bool:
        if user_id not in self.active_connections:
            return False
        
        try:
            await self.send_personal_message(message, user_id)
            return True
        except:
            return False
    
    async def send_job_progress(self, user_id: str, job_id: str, progress: int):
        message = {
            "event": "job_progress",
            "data": {
                "job_id": job_id,
                "progress": progress,
                "timestamp": datetime.utcnow().isoformat()
            }
        }
        await self.send_personal_message(message, user_id)
    
    async def send_job_complete(self, user_id: str, job_id: str, result: dict):
        message = {
            "event": "job_complete",
            "data": {
                "job_id": job_id,
                "result": result,
                "timestamp": datetime.utcnow().isoformat()
            }
        }
        await self.send_personal_message(message, user_id)
    
    async def send_job_failed(self, user_id: str, job_id: str, error: str):
        message = {
            "event": "job_failed",
            "data": {
                "job_id": job_id,
                "error": error,
                "timestamp": datetime.utcnow().isoformat()
            }
        }
        await self.send_personal_message(message, user_id)
    
    async def send_notification(self, user_id: str, notification: dict):
        message = {
            "event": "notification",
            "data": {
                **notification,
                "timestamp": datetime.utcnow().isoformat()
            }
        }
        await self.send_personal_message(message, user_id)
    
    async def send_system_update(self, update: dict):
        message = {
            "event": "system_update",
            "data": {
                **update,
                "timestamp": datetime.utcnow().isoformat()
            }
        }
        await self.broadcast(message)
    
    def get_active_user_count(self) -> int:
        return len(self.active_connections)
    
    def get_total_connections(self) -> int:
        return sum(len(connections) for connections in self.active_connections.values())


manager = ConnectionManager()
