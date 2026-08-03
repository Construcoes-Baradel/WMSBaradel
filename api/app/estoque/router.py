from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.auth.dependencies import get_current_user
from app.core.database import get_db

from app.estoque.schema import SaldoEstoqueResponse
from app.estoque.service import EstoqueService

from app.usuario.model import Usuario


router = APIRouter(
    prefix="/estoque",
    tags=["Estoque"],
)


@router.get(
    "/saldo/{sku}/{localizacao_codigo}",
    response_model=SaldoEstoqueResponse,
)
def consultar_saldo(
    sku: str,
    localizacao_codigo: str,
    db: Session = Depends(get_db),
    usuario: Usuario = Depends(get_current_user),
):

    return EstoqueService.consultar_saldo(
        db,
        sku,
        localizacao_codigo,
    )