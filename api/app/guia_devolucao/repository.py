from sqlalchemy.orm import Session, joinedload

from app.guia_devolucao.model import GuiaDevolucao
from app.trocas_devolucoes.troca_model import (
    TrocaDevolucao,
    StatusTrocaDevolucao,
)

class GuiaDevolucaoRepository:

    @staticmethod
    def buscar_por_id(
        db: Session,
        guia_id: int,
    ) -> GuiaDevolucao | None:

        return (
            db.query(GuiaDevolucao)
            .options(
                joinedload(GuiaDevolucao.fornecedor),
                joinedload(GuiaDevolucao.trocas)
                    .joinedload(TrocaDevolucao.produto),
                joinedload(GuiaDevolucao.trocas)
                    .joinedload(TrocaDevolucao.motivo),
                joinedload(GuiaDevolucao.trocas)
                    .joinedload(TrocaDevolucao.usuario),
            )
            .filter(
                GuiaDevolucao.id == guia_id,
            )
            .first()
        )

    @staticmethod
    def listar(
        db: Session,
    ) -> list[GuiaDevolucao]:

        return (
            db.query(GuiaDevolucao)
            .options(
                joinedload(GuiaDevolucao.fornecedor),
                joinedload(GuiaDevolucao.trocas),
            )
            .order_by(
                GuiaDevolucao.created_at.desc()
            )
            .all()
        )

    @staticmethod
    def criar(
        db: Session,
        guia: GuiaDevolucao,
    ) -> GuiaDevolucao:

        db.add(guia)
        db.commit()
        db.refresh(guia)

        return GuiaDevolucaoRepository.buscar_por_id(
            db,
            guia.id,
        )

    @staticmethod
    def atualizar(
        db: Session,
        guia: GuiaDevolucao,
    ) -> GuiaDevolucao:

        db.commit()
        db.refresh(guia)

        return GuiaDevolucaoRepository.buscar_por_id(
            db,
            guia.id,
        )

    @staticmethod
    def listar_disponiveis(
        db: Session,
        fornecedor_id: int,
    ) -> list[TrocaDevolucao]:

        return (
            db.query(TrocaDevolucao)
            .options(
                joinedload(TrocaDevolucao.produto),
                joinedload(TrocaDevolucao.fornecedor),
                joinedload(TrocaDevolucao.motivo),
                joinedload(TrocaDevolucao.usuario),
            )
            .filter(
                TrocaDevolucao.fornecedor_id == fornecedor_id,
                TrocaDevolucao.status == StatusTrocaDevolucao.PENDENTE,
                TrocaDevolucao.guia_id.is_(None),
            )
            .order_by(
                TrocaDevolucao.created_at.desc()
            )
            .all()
        )