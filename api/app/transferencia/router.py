from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.transferencia.schema import (
    TransferenciaCreate,
    TransferenciaResponse,
)
from app.transferencia.service import TransferenciaService

from app.auth.dependencies import get_current_user
from app.usuario.model import Usuario

router = APIRouter(
    prefix="/transferencia",
    tags=["Transferência"],
)


@router.post(
    "/",
    response_model=TransferenciaResponse,
    status_code=201,
)

def transferir(
    dados: TransferenciaCreate,
    db: Session = Depends(get_db),
    usuario: Usuario = Depends(get_current_user),
):

    return TransferenciaService.transferir(
        db,
        dados,
        usuario,
    )