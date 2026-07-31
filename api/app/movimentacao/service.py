from sqlalchemy.orm import Session

from fastapi import HTTPException

from app.movimentacao.model import MovimentacaoEstoque
from app.movimentacao.repository import MovimentacaoRepository
from app.movimentacao.schema import MovimentacaoCreate

from app.produto.repository import ProdutoRepository
from app.localizacao.repository import LocalizacaoRepository

class MovimentacaoService:

    @staticmethod
    def criar(
        db: Session,
        dados: MovimentacaoCreate,
        commit: bool = True,
    ) -> MovimentacaoEstoque:

        if dados.quantidade <= 0:
            raise HTTPException(
                status_code=400,
                detail="A quantidade deve ser maior que zero.",
            )

        if dados.tipo_movimentacao == "SAIDA":

            saldo = MovimentacaoService.calcular_saldo(
                db,
                dados.produto_sku,
                dados.localizacao_id,
            )

            if saldo < dados.quantidade:
                raise HTTPException(
                    status_code=400,
                    detail="Estoque insuficiente.",
                )

        produto = ProdutoRepository().buscar_por_sku(
            db,
            dados.produto_sku,
        )

        if not produto:
            raise HTTPException(
                status_code=404,
                detail="Produto não encontrado.",
            )


        localizacao = LocalizacaoRepository().buscar_por_id(
            db,
            dados.localizacao_id,
        )

        if not localizacao:
            raise HTTPException(
                status_code=404,
                detail="Localização não encontrada.",
            )

        movimentacao = MovimentacaoEstoque(
            produto_sku=dados.produto_sku,
            localizacao_id=dados.localizacao_id,
            tipo_movimentacao=dados.tipo_movimentacao,
            quantidade=dados.quantidade,
            observacao=dados.observacao,
            usuario=dados.usuario,
        )

        movimentacao = MovimentacaoRepository.criar(
            db,
            movimentacao,
        )

        if commit:
            db.commit()
            db.refresh(movimentacao)

        return movimentacao

    @staticmethod
    def buscar_por_id(
        db: Session,
        movimentacao_id: int,
    ) -> MovimentacaoEstoque:

        movimentacao = MovimentacaoRepository.buscar_por_id(
            db,
            movimentacao_id,
        )

        if not movimentacao:
            raise HTTPException(
                status_code=404,
                detail="Movimentação não encontrada.",
            )

        return movimentacao

    @staticmethod
    def listar_por_produto(
        db: Session,
        sku: str,
    ):

        return MovimentacaoRepository.listar_por_produto(
            db,
            sku,
        )

    @staticmethod
    def listar_por_localizacao(
        db: Session,
        localizacao_id: int,
    ):

        return MovimentacaoRepository.listar_por_localizacao(
            db,
            localizacao_id,
        )

    @staticmethod
    def calcular_saldo(
        db: Session,
        sku: str,
        localizacao_id: int,
    ) -> int:

        movimentacoes = (
            MovimentacaoRepository
            .listar_por_produto_localizacao(
                db,
                sku,
                localizacao_id,
            )
        )

        saldo = 0

        for mov in movimentacoes:

            if mov.tipo_movimentacao in (
                "ENTRADA",
                "AJUSTE_POSITIVO",
            ):
                saldo += mov.quantidade

            elif mov.tipo_movimentacao in (
                "SAIDA",
                "AJUSTE_NEGATIVO",
            ):
                saldo -= mov.quantidade

        return saldo