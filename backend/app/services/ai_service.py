from dataclasses import dataclass


@dataclass
class AIResponse:
    role: str
    content: str


class AIService:
    @staticmethod
    async def chat(*, provider: str, api_key: str, message: str) -> AIResponse:
        raise NotImplementedError("AI service will be implemented in Phase 4")
