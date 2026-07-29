from sqlalchemy.orm import Session

from app.movimentacao.model import MovimentacaoEstoque


class MovimentacaoRepository:

    @staticmethod
    def criar(
        db: Session,
        movimentacao: MovimentacaoEstoque,
    ) -> MovimentacaoEstoque:

        db.add(movimentacao)
        db.commit()
        db.refresh(movimentacao)

        return movimentacao

    @staticmethod
    def buscar_por_id(
        db: Session,
        movimentacao_id: int,
    ) -> MovimentacaoEstoque | None:

        return (
            db.query(MovimentacaoEstoque)
            .filter(MovimentacaoEstoque.id == movimentacao_id)
            .first()
        )

    @staticmethod
    def listar_por_produto(
        db: Session,
        sku: str,
    ) -> list[MovimentacaoEstoque]:

        return (
            db.query(MovimentacaoEstoque)
            .filter(MovimentacaoEstoque.produto_sku == sku)
            .order_by(MovimentacaoEstoque.created_at.desc())
            .all()
        )

    @staticmethod
    def listar_por_localizacao(
        db: Session,
        localizacao_id: int,
    ) -> list[MovimentacaoEstoque]:

        return (
            db.query(MovimentacaoEstoque)
            .filter(
                MovimentacaoEstoque.localizacao_id == localizacao_id
            )
            .order_by(MovimentacaoEstoque.created_at.desc())
            .all()
        )
    
    @staticmethod
    def listar_por_produto_localizacao(
        db: Session,
        sku: str,
        localizacao_id: int,
    ) -> list[MovimentacaoEstoque]:

        return (
            db.query(MovimentacaoEstoque)
            .filter(
                MovimentacaoEstoque.produto_sku == sku,
                MovimentacaoEstoque.localizacao_id == localizacao_id,
            )
            .all()
        )