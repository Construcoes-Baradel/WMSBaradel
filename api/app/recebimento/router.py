from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.auth.dependencies import get_current_user
from app.core.database import get_db

from app.recebimento.schema import (
    RecebimentoCreate,
    RecebimentoResponse,
)

from app.recebimento.service import RecebimentoService

from app.usuario.model import Usuario


router = APIRouter(
    prefix="/recebimento",
    tags=["Recebimento"],
)


@router.post(
    "/",
    response_model=RecebimentoResponse,
    status_code=201,
)
def receber(
    dados: RecebimentoCreate,
    db: Session = Depends(get_db),
    usuario: Usuario = Depends(get_current_user),
):

    return RecebimentoService.receber(
        db=db,
        dados=dados,
        usuario=usuario,
    )