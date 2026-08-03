from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.auth.schema import (
    LoginRequest,
    LoginResponse,
)

from app.auth.service import AuthService


router = APIRouter(
    prefix="/auth",
    tags=["Autenticação"],
)


@router.post(
    "/login",
    response_model=LoginResponse,
)
def login(
    dados: LoginRequest,
    db: Session = Depends(get_db),
):

    return AuthService.login(
        db=db,
        dados=dados,
    )