from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.estoque.schema import SaldoEstoqueResponse
from app.estoque.service import EstoqueService

router = APIRouter(
    prefix="/estoque",
    tags=["Estoque"],
)


@router.get(
    "/saldo/{sku}/{localizacao_id}",
    response_model=SaldoEstoqueResponse,
)
def consultar_saldo(
    sku: str,
    localizacao_id: int,
    db: Session = Depends(get_db),
):

    return EstoqueService.consultar_saldo(
        db,
        sku,
        localizacao_id,
    )