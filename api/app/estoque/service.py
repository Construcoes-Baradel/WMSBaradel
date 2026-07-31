from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.estoque.schema import SaldoEstoqueResponse
from app.movimentacao.service import MovimentacaoService
from app.localizacao.repository import LocalizacaoRepository


class EstoqueService:

    @staticmethod
    def consultar_saldo(
        db: Session,
        sku: str,
        localizacao_codigo: str,
    ) -> SaldoEstoqueResponse:

        localizacao = LocalizacaoRepository.buscar_por_codigo(
            db,
            localizacao_codigo,
        )

        if not localizacao:
            raise HTTPException(
                status_code=404,
                detail=f"Localização '{localizacao_codigo}' não encontrada.",
            )

        saldo = MovimentacaoService.calcular_saldo(
            db=db,
            sku=sku,
            localizacao_id=localizacao.id,
        )

        return SaldoEstoqueResponse(
            produto_sku=sku,
            localizacao_codigo=localizacao.codigo,
            saldo=saldo,
        )