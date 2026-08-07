from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.expedicao.schema import (
    ExpedicaoCreate,
    ExpedicaoResponse,
)
from app.expedicao.service import ExpedicaoService

from app.auth.dependencies import get_current_user
from app.usuario.model import Usuario

router = APIRouter(
    prefix="/expedicao",
    tags=["Expedição"],
)


@router.post(
    "/",
    response_model=ExpedicaoResponse,
    status_code=201,
    summary="Realizar expedição de produto",
)

def expedir(
    dados: ExpedicaoCreate,
    db: Session = Depends(get_db),
    usuario: Usuario = Depends(get_current_user),
):

    return ExpedicaoService.expedir(
        db,
        dados,
        usuario,
    )