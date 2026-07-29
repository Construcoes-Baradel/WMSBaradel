from sqlalchemy.orm import Session

from app.produto.model import Produto


class ProdutoRepository:

    def criar(self, db: Session, produto: Produto) -> Produto:
        db.add(produto)
        db.commit()
        db.refresh(produto)
        return produto

    def buscar_por_sku(self, db: Session, sku: str) -> Produto | None:
        return (
            db.query(Produto)
            .filter(Produto.sku == sku)
            .first()
        )

    def listar(self, db: Session) -> list[Produto]:
        return (
            db.query(Produto)
            .order_by(Produto.descricao)
            .all()
        )

    def atualizar(self, db: Session, produto: Produto) -> Produto:
        db.commit()
        db.refresh(produto)
        return produto