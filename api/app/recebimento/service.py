from sqlalchemy.orm import Session

from app.core.enums.tipo_movimentacao import TipoMovimentacao
from app.movimentacao.schema import MovimentacaoCreate
from app.movimentacao.service import MovimentacaoService
from app.recebimento.schema import (
    RecebimentoCreate,
    RecebimentoResponse,
)


class RecebimentoService:

    @staticmethod
    def receber(
        db: Session,
        dados: RecebimentoCreate,
    ) -> RecebimentoResponse:

        movimentacao = MovimentacaoCreate(
            produto_sku=dados.produto_sku,
            localizacao_id=dados.localizacao_id,
            tipo_movimentacao=TipoMovimentacao.ENTRADA,
            quantidade=dados.quantidade,
            observacao=dados.observacao,
            usuario=dados.usuario,
        )

        resultado = MovimentacaoService.criar(
            db,
            movimentacao,
        )

        return RecebimentoResponse(
            mensagem="Recebimento realizado com sucesso.",
            movimentacao_id=resultado.id,
        )