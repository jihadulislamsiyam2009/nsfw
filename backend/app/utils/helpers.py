from __future__ import annotations

from fastapi import HTTPException, status


def require(condition: bool, detail: str) -> None:
    if not condition:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=detail)
