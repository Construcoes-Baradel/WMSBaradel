from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.recebimento.schema import (
    RecebimentoCreate,
    RecebimentoResponse,
)
from app.recebimento.service import RecebimentoService

router = APIRouter(
    prefix="/recebimento",
    tags=["Recebimento"],
)


@router.post(
    "/",
    response_model=RecebimentoResponse,
)
def receber(
    dados: RecebimentoCreate,
    db: Session = Depends(get_db),
):

    return RecebimentoService.receber(
        db,
        dados,
    )