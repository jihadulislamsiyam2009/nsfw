from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from app.services.execution_service import ExecutionService
from app.routes.auth import get_current_user
from app.models.user import User

router = APIRouter()

class ExecutionRequest(BaseModel):
    code: str
    language: str

@router.post("/execute")
def execute_code(
    request: ExecutionRequest,
    current_user: User = Depends(get_current_user)
):
    if request.language == "python":
        output = ExecutionService.execute_python(request.code)
    elif request.language == "javascript":
        output = ExecutionService.execute_nodejs(request.code)
    else:
        raise HTTPException(status_code=400, detail="Unsupported language")
    
    return {"output": output}
