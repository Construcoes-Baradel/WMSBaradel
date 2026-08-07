from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.core.enums.tipo_movimentacao import TipoMovimentacao
from app.movimentacao.schema import MovimentacaoCreate
from app.movimentacao.service import MovimentacaoService

from app.transferencia.schema import (
    TransferenciaCreate,
    TransferenciaResponse,
)

from app.localizacao.repository import LocalizacaoRepository
from app.usuario.model import Usuario


class TransferenciaService:

    @staticmethod
    def transferir(
        db: Session,
        dados: TransferenciaCreate,
        usuario: Usuario,
    ) -> TransferenciaResponse:

        localizacao_origem = LocalizacaoRepository.buscar_por_codigo(
            db,
            dados.localizacao_origem_codigo,
        )

        if not localizacao_origem:
            raise HTTPException(
                status_code=404,
                detail=f"Localização de origem '{dados.localizacao_origem_codigo}' não encontrada.",
            )

        localizacao_destino = LocalizacaoRepository.buscar_por_codigo(
            db,
            dados.localizacao_destino_codigo,
        )

        if not localizacao_destino:
            raise HTTPException(
                status_code=404,
                detail=f"Localização de destino '{dados.localizacao_destino_codigo}' não encontrada.",
            )

        if localizacao_origem.id == localizacao_destino.id:
            raise HTTPException(
                status_code=400,
                detail="A localização de origem e destino devem ser diferentes.",
            )

        try:

            saida = MovimentacaoService.criar(
                db,
                MovimentacaoCreate(
                    produto_sku=dados.produto_sku,
                    localizacao_id=localizacao_origem.id,
                    tipo_movimentacao=TipoMovimentacao.SAIDA,
                    quantidade=dados.quantidade,
                    observacao=dados.observacao,
                    usuario=usuario.login,
                ),
                commit=False,
            )

            entrada = MovimentacaoService.criar(
                db,
                MovimentacaoCreate(
                    produto_sku=dados.produto_sku,
                    localizacao_id=localizacao_destino.id,
                    tipo_movimentacao=TipoMovimentacao.ENTRADA,
                    quantidade=dados.quantidade,
                    observacao=dados.observacao,
                    usuario=usuario.login,
                ),
                commit=False,
            )

            db.commit()

            db.refresh(saida)
            db.refresh(entrada)

            return TransferenciaResponse(
                mensagem="Transferência realizada com sucesso.",
                movimentacao_saida_id=saida.id,
                movimentacao_entrada_id=entrada.id,
            )

        except Exception as e:
            db.rollback()
            raise e