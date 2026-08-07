from sqlalchemy.orm import Session

from app.produto.model import Produto


class ProdutoRepository:

    @staticmethod
    def criar(
        db: Session,
        produto: Produto,
    ) -> Produto:

        db.add(produto)
        db.commit()
        db.refresh(produto)

        return produto

    @staticmethod
    def buscar_por_sku(
        db: Session,
        sku: str,
    ) -> Produto | None:

        return (
            db.query(Produto)
            .filter(Produto.sku == sku)
            .first()
        )

    @staticmethod
    def listar(
        db: Session,
    ) -> list[Produto]:

        return (
            db.query(Produto)
            .order_by(Produto.descricao)
            .all()
        )

    @staticmethod
    def atualizar(
        db: Session,
        produto: Produto,
    ) -> Produto:

        db.commit()
        db.refresh(produto)

        return produto