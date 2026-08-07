from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.trocas_devolucoes.motivo_schema import (
    MotivoCreate,
    MotivoUpdate,
    MotivoResponse,
)

from app.trocas_devolucoes.motivo_service import MotivoService


router = APIRouter(
    prefix="/motivo-devolucao",
    tags=["Motivos de Devolução"],
)


@router.get(
    "/",
    response_model=list[MotivoResponse],
)
def listar(
    db: Session = Depends(get_db),
):

    return MotivoService.listar(db)


@router.get(
    "/ativos",
    response_model=list[MotivoResponse],
)
def listar_ativos(
    db: Session = Depends(get_db),
):

    return MotivoService.listar_ativos(db)


@router.post(
    "/",
    response_model=MotivoResponse,
    status_code=201,
)
def criar(
    dados: MotivoCreate,
    db: Session = Depends(get_db),
):

    return MotivoService.criar(
        db=db,
        dados=dados,
    )


@router.put(
    "/{motivo_id}",
    response_model=MotivoResponse,
)
def atualizar(
    motivo_id: int,
    dados: MotivoUpdate,
    db: Session = Depends(get_db),
):

    return MotivoService.atualizar(
        db=db,
        motivo_id=motivo_id,
        dados=dados,
    )