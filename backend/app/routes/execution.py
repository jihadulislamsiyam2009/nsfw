from fastapi import APIRouter, Depends, HTTPException, status

from app.core.security import get_current_user

router = APIRouter(prefix="/execute", tags=["execution"])


@router.post("")
def execute(user=Depends(get_current_user)):
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="Execution will be implemented in Phase 3")


@router.get("/{execution_id}")
def get_execution(execution_id: str, user=Depends(get_current_user)):
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="Execution will be implemented in Phase 3")
