from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.fornecedor.repository import FornecedorRepository
from app.produto.repository import ProdutoRepository
from app.trocas_devolucoes.motivo_repository import MotivoRepository
from app.trocas_devolucoes.troca_model import (
    StatusTrocaDevolucao,
    TrocaDevolucao,
)
from app.trocas_devolucoes.troca_repository import (
    TrocaDevolucaoRepository,
)
from app.trocas_devolucoes.troca_schema import (
    TrocaDevolucaoCreate,
)

from app.usuario.model import Usuario

from app.trocas_devolucoes.troca_repository import TrocaDevolucaoRepository


class TrocaDevolucaoService:

    @staticmethod
    def listar_pendentes(
        db: Session,
    ):

        return TrocaDevolucaoRepository.listar_pendentes(db)

    @staticmethod
    def criar(
        db: Session,
        dados: TrocaDevolucaoCreate,
        usuario: Usuario,
    ):

        produto = ProdutoRepository.buscar_por_sku(
            db,
            dados.produto_sku,
        )

        if not produto:
            raise HTTPException(
                status_code=404,
                detail="Produto não encontrado.",
            )

        fornecedor = FornecedorRepository.buscar_por_id(
            db,
            dados.fornecedor_id,
        )

        if not fornecedor:
            raise HTTPException(
                status_code=404,
                detail="Fornecedor não encontrado.",
            )

        motivo = MotivoRepository.buscar_por_id(
            db,
            dados.motivo_id,
        )

        if not motivo:
            raise HTTPException(
                status_code=404,
                detail="Motivo não encontrado.",
            )

        troca = TrocaDevolucao(
            produto_sku=dados.produto_sku,
            marca=dados.marca.strip().upper(),
            fornecedor_id=dados.fornecedor_id,
            motivo_id=dados.motivo_id,
            usuario_id=usuario.id,
            quantidade=dados.quantidade,
            observacao=dados.observacao,
            status=StatusTrocaDevolucao.PENDENTE,
            ativo=True,
            quantidade_atendida=0,
            quantidade_pendente=dados.quantidade,
        )

        return TrocaDevolucaoRepository.criar(
            db,
            troca,
        )

    @staticmethod
    def listar(
        db: Session,
        sku: str | None = None,
        descricao: str | None = None,
        fornecedor_id: int | None = None,
        motivo_id: int | None = None,
        status: StatusTrocaDevolucao | None = None,
    ) -> list[TrocaDevolucao]:

        return TrocaDevolucaoRepository.listar(
            db=db,
            sku=sku,
            descricao=descricao,
            fornecedor_id=fornecedor_id,
            motivo_id=motivo_id,
            status=status,
        )

    @staticmethod
    def atender(
        db: Session,
        troca_id: int,
        quantidade: int,
    ) -> TrocaDevolucao:

        troca = TrocaDevolucaoRepository.buscar_por_id(
            db,
            troca_id,
        )

        if not troca:
            raise HTTPException(
                status_code=404,
                detail="Troca não encontrada.",
            )

        if troca.status == StatusTrocaDevolucao.FINALIZADO:
            raise HTTPException(
                status_code=400,
                detail="Troca já finalizada.",
            )

        if quantidade > troca.quantidade_pendente:
            raise HTTPException(
                status_code=400,
                detail="Quantidade maior que o saldo pendente.",
            )

        troca.quantidade_atendida += quantidade

        troca.quantidade_pendente -= quantidade

        if troca.quantidade_pendente == 0:
            troca.status = StatusTrocaDevolucao.FINALIZADO
        else:
            troca.status = StatusTrocaDevolucao.EM_GUIA

        return TrocaDevolucaoRepository.atualizar(
            db,
            troca,
        )

    @staticmethod
    def listar_disponiveis(
        db: Session,
        fornecedor_id: int,
    ) -> list[TrocaDevolucao]:

        return TrocaDevolucaoRepository.listar_disponiveis(
            db=db,
            fornecedor_id=fornecedor_id,
        )