from sqlalchemy.orm import Session

from app.produto_localizacao.model import ProdutoLocalizacao
from app.produto_localizacao.repository import ProdutoLocalizacaoRepository


class ProdutoLocalizacaoService:

    def __init__(self, db: Session):
        self.repository = ProdutoLocalizacaoRepository(db)

    def criar(
        self,
        produto_sku: str,
        localizacao_id: int,
        quantidade: int,
    ) -> ProdutoLocalizacao:

        existente = self.repository.buscar_por_produto_localizacao(
            produto_sku=produto_sku,
            localizacao_id=localizacao_id,
        )

        if existente:
            raise ValueError(
                "O produto já está cadastrado nesta localização."
            )

        produto_localizacao = ProdutoLocalizacao(
            produto_sku=produto_sku,
            localizacao_id=localizacao_id,
            quantidade=quantidade,
        )

        return self.repository.criar(produto_localizacao)

    def buscar_por_id(
        self,
        id: int,
    ) -> ProdutoLocalizacao | None:

        return self.repository.buscar_por_id(id)

    def listar_por_produto(
        self,
        produto_sku: str,
    ) -> list[ProdutoLocalizacao]:

        return self.repository.listar_por_produto(produto_sku)

    def listar_por_localizacao(
        self,
        localizacao_id: int,
    ) -> list[ProdutoLocalizacao]:

        return self.repository.listar_por_localizacao(localizacao_id)

    def remover(
        self,
        id: int,
    ) -> None:

        produto_localizacao = self.repository.buscar_por_id(id)

        if produto_localizacao is None:
            raise ValueError("Registro não encontrado.")

        self.repository.remover(produto_localizacao)