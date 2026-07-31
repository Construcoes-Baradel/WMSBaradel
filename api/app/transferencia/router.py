from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.transferencia.schema import (
    TransferenciaCreate,
    TransferenciaResponse,
)
from app.transferencia.service import TransferenciaService

router = APIRouter(
    prefix="/transferencia",
    tags=["Transferência"],
)


@router.post(
    "/",
    response_model=TransferenciaResponse,
)
def transferir(
    dados: TransferenciaCreate,
    db: Session = Depends(get_db),
):

    return TransferenciaService.transferir(
        db,
        dados,
    )