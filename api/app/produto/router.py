from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.produto.schema import (
    ProdutoCreate,
    ProdutoResponse,
    ProdutoUpdate,
)
from app.produto.service import ProdutoService

router = APIRouter(
    prefix="/produtos",
    tags=["Produtos"],
)

service = ProdutoService()


@router.post("/", response_model=ProdutoResponse)
def criar_produto(
    dados: ProdutoCreate,
    db: Session = Depends(get_db),
):
    try:
        return service.criar(db, dados)
    except ValueError as erro:
        raise HTTPException(status_code=400, detail=str(erro))


@router.get("/", response_model=list[ProdutoResponse])
def listar_produtos(
    db: Session = Depends(get_db),
):
    return service.listar(db)


@router.get("/{sku}", response_model=ProdutoResponse)
def buscar_produto(
    sku: str,
    db: Session = Depends(get_db),
):
    produto = service.buscar_por_sku(db, sku)

    if not produto:
        raise HTTPException(
            status_code=404,
            detail="Produto não encontrado.",
        )

    return produto


@router.put("/{sku}", response_model=ProdutoResponse)
def atualizar_produto(
    sku: str,
    dados: ProdutoUpdate,
    db: Session = Depends(get_db),
):
    try:
        return service.atualizar(db, sku, dados)
    except ValueError as erro:
        raise HTTPException(status_code=404, detail=str(erro))