from fastapi import APIRouter
from typing import List
from pydantic import BaseModel

router = APIRouter()

class Extension(BaseModel):
    id: str
    name: str
    description: str
    author: str
    version: str
    category: str

@router.get("/", response_model=List[Extension])
def get_extensions():
    return [
        Extension(id="1", name="Dracula Theme", description="A dark theme for the IDE", author="Dracula", version="1.0.0", category="Theme"),
        Extension(id="2", name="Python Intellisense", description="Advanced python support", author="Microsoft", version="2.5.0", category="Language"),
        Extension(id="3", name="ESLint", description="Find and fix problems in JS/TS", author="ESLint team", version="8.0.0", category="Linter"),
    ]
