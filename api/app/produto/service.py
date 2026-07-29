from sqlalchemy.orm import Session

from app.produto.model import Produto
from app.produto.repository import ProdutoRepository
from app.produto.schema import ProdutoCreate, ProdutoUpdate


class ProdutoService:

    def __init__(self):
        self.repository = ProdutoRepository()

    def criar(self, db: Session, dados: ProdutoCreate) -> Produto:

        existente = self.repository.buscar_por_sku(db, dados.sku)

        if existente:
            raise ValueError("Já existe um produto com este SKU.")

        produto = Produto(
            sku=dados.sku,
            codigo_barras=dados.codigo_barras,
            descricao=dados.descricao,
            marca=dados.marca,
            unidade=dados.unidade,
            ativo=dados.ativo,
        )

        return self.repository.criar(db, produto)

    def buscar_por_sku(self, db: Session, sku: str) -> Produto | None:
        return self.repository.buscar_por_sku(db, sku)

    def listar(self, db: Session) -> list[Produto]:
        return self.repository.listar(db)

    def atualizar(
        self,
        db: Session,
        sku: str,
        dados: ProdutoUpdate,
    ) -> Produto:

        produto = self.repository.buscar_por_sku(db, sku)

        if not produto:
            raise ValueError("Produto não encontrado.")

        produto.codigo_barras = dados.codigo_barras
        produto.descricao = dados.descricao
        produto.marca = dados.marca
        produto.unidade = dados.unidade
        produto.ativo = dados.ativo

        return self.repository.atualizar(db, produto)