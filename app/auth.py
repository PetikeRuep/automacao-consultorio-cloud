from fastapi import Header, HTTPException, status

from app.config import APP_TOKEN


def require_token(authorization: str | None = Header(default=None)) -> None:
    expected = f"Bearer {APP_TOKEN}"
    if authorization != expected:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido ou ausente.",
        )
