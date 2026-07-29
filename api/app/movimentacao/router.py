from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.movimentacao.schema import (
    MovimentacaoCreate,
    MovimentacaoResponse,
)
from app.movimentacao.service import MovimentacaoService

router = APIRouter(
    prefix="/movimentacao",
    tags=["Movimentação"],
)


@router.post(
    "/",
    response_model=MovimentacaoResponse,
)
def criar_movimentacao(
    dados: MovimentacaoCreate,
    db: Session = Depends(get_db),
):

    return MovimentacaoService.criar(
        db,
        dados,
    )


@router.get(
    "/{movimentacao_id}",
    response_model=MovimentacaoResponse,
)
def buscar_movimentacao(
    movimentacao_id: int,
    db: Session = Depends(get_db),
):

    return MovimentacaoService.buscar_por_id(
        db,
        movimentacao_id,
    )


@router.get(
    "/produto/{sku}",
    response_model=List[MovimentacaoResponse],
)
def listar_por_produto(
    sku: str,
    db: Session = Depends(get_db),
):

    return MovimentacaoService.listar_por_produto(
        db,
        sku,
    )


@router.get(
    "/localizacao/{localizacao_id}",
    response_model=List[MovimentacaoResponse],
)
def listar_por_localizacao(
    localizacao_id: int,
    db: Session = Depends(get_db),
):

    return MovimentacaoService.listar_por_localizacao(
        db,
        localizacao_id,
    )