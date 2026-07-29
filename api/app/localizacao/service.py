from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.localizacao.model import Localizacao
from app.localizacao.repository import LocalizacaoRepository
from app.localizacao.schema import (
    LocalizacaoCreate,
    LocalizacaoUpdate,
)


class LocalizacaoService:

    def __init__(self):
        self.repository = LocalizacaoRepository()

    def listar(self, db: Session):
        return self.repository.listar(db)

    def buscar_por_id(
        self,
        db: Session,
        localizacao_id: int,
    ):
        localizacao = self.repository.buscar_por_id(
            db,
            localizacao_id,
        )

        if not localizacao:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Localização não encontrada.",
            )

        return localizacao

    def criar(
        self,
        db: Session,
        dados: LocalizacaoCreate,
    ):
        existente = self.repository.buscar_por_codigo(
            db,
            dados.codigo,
        )

        if existente:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Já existe uma localização com esse código.",
            )

        localizacao = Localizacao(**dados.model_dump())

        return self.repository.criar(
            db,
            localizacao,
        )

    def atualizar(
        self,
        db: Session,
        localizacao_id: int,
        dados: LocalizacaoUpdate,
    ):
        localizacao = self.buscar_por_id(
            db,
            localizacao_id,
        )

        if dados.codigo is not None:
            existente = self.repository.buscar_por_codigo(
                db,
                dados.codigo,
            )

            if existente and existente.id != localizacao.id:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Já existe uma localização com esse código.",
                )

        for campo, valor in dados.model_dump(exclude_unset=True).items():
            setattr(localizacao, campo, valor)

        return self.repository.atualizar(
            db,
            localizacao,
        )

    def excluir(
        self,
        db: Session,
        localizacao_id: int,
    ):
        localizacao = self.buscar_por_id(
            db,
            localizacao_id,
        )

        self.repository.excluir(
            db,
            localizacao,
        )