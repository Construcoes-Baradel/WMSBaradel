from sqlalchemy.orm import Session

from app.produto_localizacao.model import ProdutoLocalizacao


class ProdutoLocalizacaoRepository:

    def __init__(self, db: Session):
        self.db = db

    def buscar_por_id(
        self,
        id: int,
    ) -> ProdutoLocalizacao | None:

        return (
            self.db.query(ProdutoLocalizacao)
            .filter(ProdutoLocalizacao.id == id)
            .first()
        )

    def buscar_por_produto_localizacao(
        self,
        produto_sku: str,
        localizacao_id: int,
    ) -> ProdutoLocalizacao | None:

        return (
            self.db.query(ProdutoLocalizacao)
            .filter(
                ProdutoLocalizacao.produto_sku == produto_sku,
                ProdutoLocalizacao.localizacao_id == localizacao_id,
            )
            .first()
        )

    def listar_por_produto(
        self,
        produto_sku: str,
    ) -> list[ProdutoLocalizacao]:

        return (
            self.db.query(ProdutoLocalizacao)
            .filter(
                ProdutoLocalizacao.produto_sku == produto_sku,
            )
            .all()
        )

    def listar_por_localizacao(
        self,
        localizacao_id: int,
    ) -> list[ProdutoLocalizacao]:

        return (
            self.db.query(ProdutoLocalizacao)
            .filter(
                ProdutoLocalizacao.localizacao_id == localizacao_id,
            )
            .all()
        )

    def criar(
        self,
        produto_localizacao: ProdutoLocalizacao,
    ) -> ProdutoLocalizacao:

        self.db.add(produto_localizacao)
        self.db.commit()
        self.db.refresh(produto_localizacao)

        return produto_localizacao

    def atualizar(
        self,
        produto_localizacao: ProdutoLocalizacao,
    ) -> ProdutoLocalizacao:

        self.db.commit()
        self.db.refresh(produto_localizacao)

        return produto_localizacao

    def remover(
        self,
        produto_localizacao: ProdutoLocalizacao,
    ) -> None:

        self.db.delete(produto_localizacao)
        self.db.commit()