from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.fornecedor.schema import (
    FornecedorCreate,
    FornecedorUpdate,
    FornecedorResponse,
)

from app.fornecedor.service import FornecedorService

router = APIRouter(
    prefix="/fornecedor",
    tags=["Fornecedor"],
)


@router.get(
    "/",
    response_model=list[FornecedorResponse],
)
def listar(
    db: Session = Depends(get_db),
):

    return FornecedorService.listar(db)


@router.get(
    "/ativos",
    response_model=list[FornecedorResponse],
)
def listar_ativos(
    db: Session = Depends(get_db),
):

    return FornecedorService.listar_ativos(db)


@router.post(
    "/",
    response_model=FornecedorResponse,
    status_code=201,
)
def criar(
    dados: FornecedorCreate,
    db: Session = Depends(get_db),
):

    return FornecedorService.criar(
        db=db,
        dados=dados,
    )


@router.put(
    "/{fornecedor_id}",
    response_model=FornecedorResponse,
)
def atualizar(
    fornecedor_id: int,
    dados: FornecedorUpdate,
    db: Session = Depends(get_db),
):

    return FornecedorService.atualizar(
        db=db,
        fornecedor_id=fornecedor_id,
        dados=dados,
    )