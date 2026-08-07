from sqlalchemy.orm import Session

from app.core.enums.tipo_movimentacao import TipoMovimentacao
from app.movimentacao.schema import MovimentacaoCreate
from app.movimentacao.service import MovimentacaoService
from app.expedicao.schema import (
    ExpedicaoCreate,
    ExpedicaoResponse,
)

from app.localizacao.repository import LocalizacaoRepository

from app.usuario.model import Usuario

from fastapi import HTTPException

class ExpedicaoService:

    @staticmethod
    def expedir(
        db: Session,
        dados: ExpedicaoCreate,
        usuario: Usuario,
    ) -> ExpedicaoResponse:

        if dados.quantidade <= 0:
            raise HTTPException(
                status_code=400,
                detail="A quantidade deve ser maior que zero.",
            )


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
            tipo_movimentacao=TipoMovimentacao.SAIDA,
            quantidade=dados.quantidade,
            observacao=dados.observacao,
            usuario=usuario.login,
        )

        resultado = MovimentacaoService.criar(
            db,
            movimentacao,
        )

        return ExpedicaoResponse(
            mensagem="Expedição realizada com sucesso.",
            movimentacao_id=resultado.id,
        )