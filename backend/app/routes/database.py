from fastapi import APIRouter, Depends
from typing import Any
from sqlalchemy import inspect
from app.core.database import engine
from app.routes.auth import get_current_user

router = APIRouter()

@router.get("/tables")
def get_tables(current_user: Any = Depends(get_current_user)):
    inspector = inspect(engine)
    return inspector.get_table_names()

@router.get("/table/{table_name}/schema")
def get_table_schema(table_name: str, current_user: Any = Depends(get_current_user)):
    inspector = inspect(engine)
    return inspector.get_columns(table_name)
