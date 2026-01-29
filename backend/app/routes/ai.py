from fastapi import APIRouter, Depends, HTTPException, status

from app.core.security import get_current_user
from app.schemas.ai import AIChatRequest

router = APIRouter(prefix="/ai", tags=["ai"])


@router.post("/chat")
async def chat(payload: AIChatRequest, user=Depends(get_current_user)):
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="AI integration will be implemented in Phase 4")


@router.post("/generate-code")
async def generate_code(user=Depends(get_current_user)):
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="AI integration will be implemented in Phase 4")


@router.post("/explain")
async def explain(user=Depends(get_current_user)):
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="AI integration will be implemented in Phase 4")


@router.post("/fix")
async def fix(user=Depends(get_current_user)):
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="AI integration will be implemented in Phase 4")


@router.put("/config")
async def set_config(user=Depends(get_current_user)):
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="AI integration will be implemented in Phase 4")


@router.get("/config")
async def get_config(user=Depends(get_current_user)):
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="AI integration will be implemented in Phase 4")
