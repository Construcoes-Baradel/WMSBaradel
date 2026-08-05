from typing import Optional

from fastapi import (
    APIRouter,
    Depends,
    Query,
    status,
)

from sqlalchemy.orm import Session

from app.auth.dependencies import get_current_user
from app.core.database import get_db

from app.inventario.schema import (
    InventarioCreate,
    InventarioResponse,
    InventarioContagemRequest,
    InventarioItemResponse,
    InventarioListaResponse,
    InventarioItemListaResponse,
    InventarioItemPaginaResponse,
    InventarioRecontagemRequest,
    InventarioDashboardResponse,
    InventarioAprovacaoRequest,
)

from app.inventario.service import InventarioService
from app.usuario.model import Usuario


router = APIRouter(
    prefix="/inventarios",
    tags=["Inventário"],
)

# ==========================================================
# LISTAGEM
# ==========================================================

@router.get(
    "",
    response_model=list[InventarioListaResponse],
)
def listar_inventarios(
    db: Session = Depends(get_db),
):

    return InventarioService.listar(
        db=db,
    )


@router.get(
    "/{inventario_id}",
    response_model=InventarioResponse,
)
def buscar_inventario(
    inventario_id: int,
    db: Session = Depends(get_db),
):

    return InventarioService.buscar_por_id(
        db=db,
        inventario_id=inventario_id,
    )


@router.get(
    "/{inventario_id}/dashboard",
    response_model=InventarioDashboardResponse,
)
def dashboard(
    inventario_id: int,
    db: Session = Depends(get_db),
):

    return InventarioService.dashboard(
        db=db,
        inventario_id=inventario_id,
    )

@router.get(
    "/{inventario_id}/itens",
    response_model=InventarioItemPaginaResponse,
)
def listar_itens(
    inventario_id: int,

    status: Optional[str] = Query(None),

    resultado: Optional[str] = Query(None),

    busca: Optional[str] = Query(
        None,
        description="Pesquisar por SKU, descrição ou localização",
    ),

    pagina: int = Query(
        1,
        ge=1,
    ),

    itens_por_pagina: int = Query(
        50,
        ge=1,
        le=200,
    ),

    ordenar: str = Query(
        "ordem_contagem",
        description="Campo para ordenação",
    ),

    ordem: str = Query(
        "asc",
        pattern="^(asc|desc)$",
        description="Direção da ordenação",
    ),

    somente_divergencia: bool = Query(
        False,
        description="Retorna apenas itens com divergência",
    ),

    db: Session = Depends(get_db),
):

    return InventarioService.listar_itens(
        db=db,
        inventario_id=inventario_id,
        status=status,
        resultado=resultado,
        busca=busca,
        pagina=pagina,
        itens_por_pagina=itens_por_pagina,
        ordenar=ordenar,
        ordem=ordem,
        somente_divergencia=somente_divergencia,
    )
# ==========================================================
# OPERAÇÕES
# ==========================================================

@router.post(
    "",
    response_model=InventarioResponse,
    status_code=status.HTTP_201_CREATED,
)
def abrir_inventario(
    dados: InventarioCreate,
    db: Session = Depends(get_db),
    usuario: Usuario = Depends(get_current_user),
):

    return InventarioService.abrir(
        db=db,
        dados=dados,
        usuario_id=usuario.id,
    )


@router.post(
    "/{inventario_id}/contagem",
    response_model=InventarioItemResponse,
)
def contar_item(
    inventario_id: int,
    dados: InventarioContagemRequest,
    db: Session = Depends(get_db),
    usuario: Usuario = Depends(get_current_user),
):

    return InventarioService.contar(
        db=db,
        inventario_id=inventario_id,
        dados=dados,
        usuario_id=usuario.id,
    )

@router.post(
    "/{inventario_id}/recontagem",
    response_model=InventarioItemResponse,
)
def recontar_item(
    inventario_id: int,
    dados: InventarioRecontagemRequest,
    db: Session = Depends(get_db),
    usuario: Usuario = Depends(get_current_user),
):

    return InventarioService.recontar(
        db=db,
        inventario_id=inventario_id,
        dados=dados,
        usuario_id=usuario.id,
    )

@router.post(
    "/{inventario_id}/aprovar-divergencia",
    response_model=InventarioItemResponse,
)
def aprovar_divergencia(
    inventario_id: int,
    dados: InventarioAprovacaoRequest,
    db: Session = Depends(get_db),
    usuario: Usuario = Depends(get_current_user),
):

    return InventarioService.aprovar_divergencia(
        db=db,
        inventario_id=inventario_id,
        dados=dados,
        usuario_id=usuario.id,
    )

@router.post(
    "/{inventario_id}/finalizar",
    response_model=InventarioResponse,
)
def finalizar_inventario(
    inventario_id: int,
    db: Session = Depends(get_db),
    usuario: Usuario = Depends(get_current_user),
):

    return InventarioService.finalizar(
        db=db,
        inventario_id=inventario_id,
        usuario_id=usuario.id,
    )


@router.post(
    "/{inventario_id}/gerar-ajustes",
)
def gerar_ajustes(
    inventario_id: int,
    db: Session = Depends(get_db),
    usuario: Usuario = Depends(get_current_user),
):

    return InventarioService.gerar_ajustes(
        db=db,
        inventario_id=inventario_id,
        usuario_id=usuario.id,
    )