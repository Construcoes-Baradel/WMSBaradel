from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from fastapi import (
    APIRouter,
    Depends,
)

from app.auth.dependencies import get_current_user
from app.core.database import get_db

from app.trocas_devolucoes.troca_schema import (
    TrocaDevolucaoCreate,
    TrocaDevolucaoResponse,
)

from app.trocas_devolucoes.troca_service import (
    TrocaDevolucaoService,
)

from app.usuario.model import Usuario

from app.trocas_devolucoes.troca_model import StatusTrocaDevolucao

from app.trocas_devolucoes.troca_schema import (
    AtenderTrocaRequest,
)


router = APIRouter(
    prefix="/troca-devolucao",
    tags=["Trocas / Devoluções"],
)

@router.patch(
    "/{troca_id}/atender",
    response_model=TrocaDevolucaoResponse,
    summary="Atender troca/devolução",
)
def atender(
    troca_id: int,
    dados: AtenderTrocaRequest,
    db: Session = Depends(get_db),
):

    return TrocaDevolucaoService.atender(
        db=db,
        troca_id=troca_id,
        quantidade=dados.quantidade,
    )

@router.get(
    "/",
    response_model=list[TrocaDevolucaoResponse],
    summary="Listar Trocas/Devoluções",
)
def listar(
    sku: str | None = None,
    descricao: str | None = None,
    fornecedor_id: int | None = None,
    motivo_id: int | None = None,
    status: StatusTrocaDevolucao | None = None,
    db: Session = Depends(get_db),
):

    return TrocaDevolucaoService.listar(
        db=db,
        sku=sku,
        descricao=descricao,
        fornecedor_id=fornecedor_id,
        motivo_id=motivo_id,
        status=status,
    )

@router.post(
    "/",
    response_model=TrocaDevolucaoResponse,
    status_code=201,
)
def criar(
    dados: TrocaDevolucaoCreate,
    db: Session = Depends(get_db),
    usuario: Usuario = Depends(get_current_user),
):

    return TrocaDevolucaoService.criar(
        db=db,
        dados=dados,
        usuario=usuario,
    )


@router.get(
    "/pendentes",
    response_model=list[TrocaDevolucaoResponse],
)
def listar_pendentes(
    db: Session = Depends(get_db),
):

    return TrocaDevolucaoService.listar_pendentes(
        db=db,
    )

@router.get(
    "/disponiveis",
    response_model=list[TrocaDevolucaoResponse],
)
def listar_disponiveis(
    fornecedor_id: int,
    db: Session = Depends(get_db),
):

    return TrocaDevolucaoService.listar_disponiveis(
        db=db,
        fornecedor_id=fornecedor_id,
    )