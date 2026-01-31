from fastapi import APIRouter, Depends
from pydantic import BaseModel
from app.services.ai_service import AIService
from app.routes.auth import get_current_user
from app.models.user import User

router = APIRouter()
ai_service = AIService()

class PromptRequest(BaseModel):
    prompt: str
    code: str = ""
    language: str = ""

@router.post("/chat")
async def chat(request: PromptRequest, current_user: User = Depends(get_current_user)):
    response = await ai_service.get_openai_completion(request.prompt)
    return {"response": response}

@router.post("/generate")
async def generate(request: PromptRequest, current_user: User = Depends(get_current_user)):
    code = await ai_service.generate_code(request.prompt, request.language)
    return {"code": code}

@router.post("/explain")
async def explain(request: PromptRequest, current_user: User = Depends(get_current_user)):
    explanation = await ai_service.explain_code(request.code)
    return {"explanation": explanation}

@router.post("/fix")
async def fix(request: PromptRequest, current_user: User = Depends(get_current_user)):
    fixed_code = await ai_service.fix_bugs(request.code)
    return {"code": fixed_code}
