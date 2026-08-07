from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.trocas_devolucoes.motivo_model import MotivoDevolucao
from app.trocas_devolucoes.motivo_repository import MotivoRepository
from app.trocas_devolucoes.motivo_schema import (
    MotivoCreate,
    MotivoUpdate,
)


class MotivoService:

    @staticmethod
    def listar(
        db: Session,
    ):

        return MotivoRepository.listar(db)

    @staticmethod
    def listar_ativos(
        db: Session,
    ):

        return MotivoRepository.listar_ativos(db)

    @staticmethod
    def criar(
        db: Session,
        dados: MotivoCreate,
    ):

        descricao = dados.descricao.strip().upper()

        motivo_existente = MotivoRepository.buscar_por_descricao(
            db,
            descricao,
        )

        if motivo_existente:
            raise HTTPException(
                status_code=400,
                detail="Já existe um motivo com essa descrição.",
            )

        motivo = MotivoDevolucao(
            descricao=descricao,
        )

        return MotivoRepository.criar(
            db,
            motivo,
        )

    @staticmethod
    def atualizar(
        db: Session,
        motivo_id: int,
        dados: MotivoUpdate,
    ):

        motivo = MotivoRepository.buscar_por_id(
            db,
            motivo_id,
        )

        if not motivo:
            raise HTTPException(
                status_code=404,
                detail="Motivo não encontrado.",
            )

        descricao = dados.descricao.strip().upper()

        motivo_existente = MotivoRepository.buscar_por_descricao(
            db,
            descricao,
        )

        if (
            motivo_existente
            and motivo_existente.id != motivo.id
        ):
            raise HTTPException(
                status_code=400,
                detail="Já existe um motivo com essa descrição.",
            )

        motivo.descricao = descricao
        motivo.ativo = dados.ativo

        return MotivoRepository.atualizar(
            db,
            motivo,
        )