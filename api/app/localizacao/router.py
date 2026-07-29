from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.localizacao.schema import (
    LocalizacaoCreate,
    LocalizacaoResponse,
    LocalizacaoUpdate,
)
from app.localizacao.service import LocalizacaoService

router = APIRouter(
    prefix="/localizacoes",
    tags=["Localizações"],
)

service = LocalizacaoService()


@router.get(
    "/",
    response_model=list[LocalizacaoResponse],
)
def listar(db: Session = Depends(get_db)):
    return service.listar(db)


@router.get(
    "/{localizacao_id}",
    response_model=LocalizacaoResponse,
)
def buscar(
    localizacao_id: int,
    db: Session = Depends(get_db),
):
    return service.buscar_por_id(
        db,
        localizacao_id,
    )


@router.post(
    "/",
    response_model=LocalizacaoResponse,
    status_code=status.HTTP_201_CREATED,
)
def criar(
    dados: LocalizacaoCreate,
    db: Session = Depends(get_db),
):
    return service.criar(
        db,
        dados,
    )


@router.put(
    "/{localizacao_id}",
    response_model=LocalizacaoResponse,
)
def atualizar(
    localizacao_id: int,
    dados: LocalizacaoUpdate,
    db: Session = Depends(get_db),
):
    return service.atualizar(
        db,
        localizacao_id,
        dados,
    )


@router.delete(
    "/{localizacao_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def excluir(
    localizacao_id: int,
    db: Session = Depends(get_db),
):
    service.excluir(
        db,
        localizacao_id,
    )

    return Response(status_code=status.HTTP_204_NO_CONTENT)