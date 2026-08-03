from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.auth.dependencies import get_current_user
from app.core.database import get_db

from app.produto_localizacao.schema import (
    ProdutoLocalizacaoCreate,
    ProdutoLocalizacaoResponse,
)

from app.produto_localizacao.service import (
    ProdutoLocalizacaoService,
)

from app.usuario.model import Usuario


router = APIRouter(
    prefix="/produto-localizacao",
    tags=["Produto Localização"],
)


@router.post(
    "/",
    response_model=ProdutoLocalizacaoResponse,
)
def criar(
    dados: ProdutoLocalizacaoCreate,
    db: Session = Depends(get_db),
    usuario: Usuario = Depends(get_current_user),
):

    service = ProdutoLocalizacaoService(db)

    try:
        return service.criar(
            produto_sku=dados.produto_sku,
            localizacao_id=dados.localizacao_id,
            quantidade=dados.quantidade,
        )

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e),
        )


@router.get(
    "/{id}",
    response_model=ProdutoLocalizacaoResponse,
)
def buscar_por_id(
    id: int,
    db: Session = Depends(get_db),
    usuario: Usuario = Depends(get_current_user),
):

    service = ProdutoLocalizacaoService(db)

    registro = service.buscar_por_id(id)

    if registro is None:
        raise HTTPException(
            status_code=404,
            detail="Registro não encontrado.",
        )

    return registro


@router.get(
    "/produto/{produto_sku}",
    response_model=list[ProdutoLocalizacaoResponse],
)
def listar_por_produto(
    produto_sku: str,
    db: Session = Depends(get_db),
    usuario: Usuario = Depends(get_current_user),
):

    service = ProdutoLocalizacaoService(db)

    return service.listar_por_produto(produto_sku)


@router.get(
    "/localizacao/{localizacao_id}",
    response_model=list[ProdutoLocalizacaoResponse],
)
def listar_por_localizacao(
    localizacao_id: int,
    db: Session = Depends(get_db),
    usuario: Usuario = Depends(get_current_user),
):

    service = ProdutoLocalizacaoService(db)

    return service.listar_por_localizacao(localizacao_id)


@router.delete(
    "/{id}",
)
def remover(
    id: int,
    db: Session = Depends(get_db),
    usuario: Usuario = Depends(get_current_user),
):

    service = ProdutoLocalizacaoService(db)

    try:
        service.remover(id)

    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e),
        )

    return {
        "message": "Registro removido com sucesso."
    }