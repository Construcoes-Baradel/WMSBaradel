from app.estoque.schema import SaldoEstoqueResponse
from app.movimentacao.service import MovimentacaoService
from sqlalchemy.orm import Session


class EstoqueService:

    @staticmethod
    def consultar_saldo(
        db: Session,
        sku: str,
        localizacao_id: int,
    ) -> SaldoEstoqueResponse:

        saldo = MovimentacaoService.calcular_saldo(
            db,
            sku,
            localizacao_id,
        )

        return SaldoEstoqueResponse(
            produto_sku=sku,
            localizacao_id=localizacao_id,
            saldo=saldo,
        )