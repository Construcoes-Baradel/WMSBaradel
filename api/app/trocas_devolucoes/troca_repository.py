from sqlalchemy.orm import Session, joinedload

from app.trocas_devolucoes.troca_model import (
    StatusTrocaDevolucao,
    TrocaDevolucao,
)

from app.produto.model import Produto


class TrocaDevolucaoRepository:

    @staticmethod
    def buscar_por_id(
        db: Session,
        troca_id: int,
    ) -> TrocaDevolucao | None:

        return (
            db.query(TrocaDevolucao)
            .options(
                joinedload(TrocaDevolucao.produto),
                joinedload(TrocaDevolucao.fornecedor),
                joinedload(TrocaDevolucao.motivo),
                joinedload(TrocaDevolucao.usuario),
            )
            .filter(
                TrocaDevolucao.id == troca_id
            )
            .first()
        )

    @staticmethod
    def listar_pendentes(
        db: Session,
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
                TrocaDevolucao.status == StatusTrocaDevolucao.PENDENTE
            )
            .order_by(
                TrocaDevolucao.created_at.desc()
            )
            .all()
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

    @staticmethod
    def criar(
        db: Session,
        troca: TrocaDevolucao,
    ) -> TrocaDevolucao:

        db.add(troca)
        db.commit()
        db.refresh(troca)

        return TrocaDevolucaoRepository.buscar_por_id(
            db,
            troca.id,
        )

    @staticmethod
    def atualizar(
        db: Session,
        troca: TrocaDevolucao,
    ) -> TrocaDevolucao:

        db.commit()
        db.refresh(troca)

        return troca

    @staticmethod
    def listar(
        db: Session,
        sku: str | None = None,
        descricao: str | None = None,
        fornecedor_id: int | None = None,
        motivo_id: int | None = None,
        status: StatusTrocaDevolucao | None = None,
    ) -> list[TrocaDevolucao]:

        query = (
            db.query(TrocaDevolucao)
            .join(TrocaDevolucao.produto)
            .options(
                joinedload(TrocaDevolucao.produto),
                joinedload(TrocaDevolucao.fornecedor),
                joinedload(TrocaDevolucao.motivo),
                joinedload(TrocaDevolucao.usuario),
            )
        )

        if sku:
            query = query.filter(
                TrocaDevolucao.produto_sku.ilike(f"%{sku}%")
            )

        if descricao:
            query = query.filter(
                TrocaDevolucao.produto.has(
                    Produto.descricao.ilike(f"%{descricao}%")
                )
            )

        if fornecedor_id:
            query = query.filter(
                TrocaDevolucao.fornecedor_id == fornecedor_id
            )

        if motivo_id:
            query = query.filter(
                TrocaDevolucao.motivo_id == motivo_id
            )

        if status:
            query = query.filter(
                TrocaDevolucao.status == status
            )

        return (
            query.order_by(
                TrocaDevolucao.created_at.desc()
            )
            .all()
        )