from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.guia_devolucao.schema import (
    GuiaAdicionarTroca,
    GuiaDevolucaoCreate,
    GuiaDevolucaoResponse,
    GuiaDevolucaoUpdate,
)

from app.guia_devolucao.service import GuiaDevolucaoService

router = APIRouter(
    prefix="/guia-devolucao",
    tags=["Guia de Devolução"],
)


@router.post(
    "/",
    response_model=GuiaDevolucaoResponse,
    status_code=201,
)
def criar(
    dados: GuiaDevolucaoCreate,
    db: Session = Depends(get_db),
):
    return GuiaDevolucaoService.criar(
        db=db,
        dados=dados,
    )


@router.get(
    "/",
    response_model=list[GuiaDevolucaoResponse],
)
def listar(
    db: Session = Depends(get_db),
):
    return GuiaDevolucaoService.listar(db)


@router.get(
    "/{guia_id}",
    response_model=GuiaDevolucaoResponse,
)
def buscar(
    guia_id: int,
    db: Session = Depends(get_db),
):
    return GuiaDevolucaoService.buscar(
        db,
        guia_id,
    )


@router.patch(
    "/{guia_id}",
    response_model=GuiaDevolucaoResponse,
)
def atualizar(
    guia_id: int,
    dados: GuiaDevolucaoUpdate,
    db: Session = Depends(get_db),
):
    return GuiaDevolucaoService.atualizar(
        db,
        guia_id,
        dados,
    )

@router.post(
    "/{guia_id}/trocas",
    response_model=GuiaDevolucaoResponse,
)
def adicionar_troca(
    guia_id: int,
    dados: GuiaAdicionarTroca,
    db: Session = Depends(get_db),
):

    return GuiaDevolucaoService.adicionar_troca(
        db=db,
        guia_id=guia_id,
        troca_id=dados.troca_id,
    )

@router.patch(
    "/{guia_id}/enviar",
    response_model=GuiaDevolucaoResponse,
)
def enviar(
    guia_id: int,
    db: Session = Depends(get_db),
):
    return GuiaDevolucaoService.enviar(
        db=db,
        guia_id=guia_id,
    )

@router.patch(
    "/{guia_id}/finalizar",
    response_model=GuiaDevolucaoResponse,
)
def finalizar(
    guia_id: int,
    db: Session = Depends(get_db),
):
    return GuiaDevolucaoService.finalizar(
        db=db,
        guia_id=guia_id,
    )

@router.patch(
    "/{guia_id}/cancelar",
    response_model=GuiaDevolucaoResponse,
)
def cancelar(
    guia_id: int,
    db: Session = Depends(get_db),
):
    return GuiaDevolucaoService.cancelar(
        db=db,
        guia_id=guia_id,
    )

@router.delete(
    "/{guia_id}/trocas/{troca_id}",
    response_model=GuiaDevolucaoResponse,
)
def remover_troca(
    guia_id: int,
    troca_id: int,
    db: Session = Depends(get_db),
):
    return GuiaDevolucaoService.remover_troca(
        db=db,
        guia_id=guia_id,
        troca_id=troca_id,
    )

@router.delete(
    "/{guia_id}/trocas/{troca_id}",
    response_model=GuiaDevolucaoResponse,
)
def remover_troca(
    guia_id: int,
    troca_id: int,
    db: Session = Depends(get_db),
):
    return GuiaDevolucaoService.remover_troca(
        db=db,
        guia_id=guia_id,
        troca_id=troca_id,
    )

