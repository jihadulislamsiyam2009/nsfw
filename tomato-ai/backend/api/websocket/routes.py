"""
WebSocket Routes
"""
from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Depends
from typing import Optional
from .manager import manager

router = APIRouter()


@router.websocket("/ws/{user_id}")
async def websocket_endpoint(websocket: WebSocket, user_id: str):
    await manager.connect(user_id, websocket)
    
    try:
        while True:
            data = await websocket.receive_json()
            
            if data.get("event") == "ping":
                await manager.send_personal_message({
                    "event": "pong",
                    "data": {"timestamp": data.get("timestamp")}
                }, user_id)
            
            elif data.get("event") == "subscribe":
                job_id = data.get("data", {}).get("job_id")
                if job_id:
                    await manager.send_personal_message({
                        "event": "subscribed",
                        "data": {"job_id": job_id}
                    }, user_id)
    
    except WebSocketDisconnect:
        manager.disconnect(user_id, websocket)
    except Exception as e:
        manager.disconnect(user_id, websocket)
