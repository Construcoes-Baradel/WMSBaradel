from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.expedicao.schema import (
    ExpedicaoCreate,
    ExpedicaoResponse,
)
from app.expedicao.service import ExpedicaoService

router = APIRouter(
    prefix="/expedicao",
    tags=["Expedição"],
)


@router.post(
    "/",
    response_model=ExpedicaoResponse,
)
def expedir(
    dados: ExpedicaoCreate,
    db: Session = Depends(get_db),
):

    return ExpedicaoService.expedir(
        db,
        dados,
    )