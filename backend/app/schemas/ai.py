from pydantic import BaseModel


class AIChatRequest(BaseModel):
    project_id: str
    message: str


class AIChatResponse(BaseModel):
    message: dict
