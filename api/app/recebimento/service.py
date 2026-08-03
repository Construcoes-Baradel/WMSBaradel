from sqlalchemy.orm import Session

from app.core.enums.tipo_movimentacao import TipoMovimentacao
from app.movimentacao.schema import MovimentacaoCreate
from app.movimentacao.service import MovimentacaoService
from app.recebimento.schema import (
    RecebimentoCreate,
    RecebimentoResponse,
)

from app.localizacao.repository import LocalizacaoRepository

from fastapi import HTTPException

from app.usuario.model import Usuario


class RecebimentoService:

    @staticmethod
    def receber(
        db: Session,
        dados: RecebimentoCreate,
        usuario: Usuario,
    ) -> RecebimentoResponse:

        localizacao = LocalizacaoRepository.buscar_por_codigo(
            db,
            dados.localizacao_codigo,
        )

        if not localizacao:
            raise HTTPException(
                status_code=404,
                detail=f"Localização '{dados.localizacao_codigo}' não encontrada.",
            )

        movimentacao = MovimentacaoCreate(
            produto_sku=dados.produto_sku,
            localizacao_id=localizacao.id,
            tipo_movimentacao=TipoMovimentacao.ENTRADA,
            quantidade=dados.quantidade,
            observacao=dados.observacao,
            usuario=usuario.login,
        )

        resultado = MovimentacaoService.criar(
            db,
            movimentacao,
        )

        return RecebimentoResponse(
            mensagem="Recebimento realizado com sucesso.",
            movimentacao_id=resultado.id,
        )