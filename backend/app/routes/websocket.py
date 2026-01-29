from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.core.security import decode_token
from app.models.user import User
from app.services.ws_manager import ws_manager

router = APIRouter(tags=["websocket"])


@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    token = websocket.query_params.get("token")
    project_id = websocket.query_params.get("projectId") or "global"

    if not token:
        await websocket.close(code=1008)
        return

    try:
        payload = decode_token(token)
    except Exception:
        await websocket.close(code=1008)
        return

    if payload.get("type") != "access":
        await websocket.close(code=1008)
        return

    user_id = payload.get("sub")
    if not user_id:
        await websocket.close(code=1008)
        return

    db: Session = SessionLocal()
    connected = False
    try:
        user = db.get(User, user_id)
        if not user:
            await websocket.close(code=1008)
            return

        await ws_manager.connect(project_id, websocket)
        connected = True
        await websocket.send_json({"type": "connected", "projectId": project_id})

        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        pass
    finally:
        if connected:
            await ws_manager.disconnect(project_id, websocket)
        db.close()
