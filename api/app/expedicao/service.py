from sqlalchemy.orm import Session

from app.core.enums.tipo_movimentacao import TipoMovimentacao
from app.movimentacao.schema import MovimentacaoCreate
from app.movimentacao.service import MovimentacaoService
from app.expedicao.schema import (
    ExpedicaoCreate,
    ExpedicaoResponse,
)


class ExpedicaoService:

    @staticmethod
    def expedir(
        db: Session,
        dados: ExpedicaoCreate,
    ) -> ExpedicaoResponse:

        movimentacao = MovimentacaoCreate(
            produto_sku=dados.produto_sku,
            localizacao_id=dados.localizacao_id,
            tipo_movimentacao=TipoMovimentacao.SAIDA,
            quantidade=dados.quantidade,
            observacao=dados.observacao,
            usuario=dados.usuario,
        )

        resultado = MovimentacaoService.criar(
            db,
            movimentacao,
        )

        return ExpedicaoResponse(
            mensagem="Expedição realizada com sucesso.",
            movimentacao_id=resultado.id,
        )