from pydantic import BaseModel


class SaldoEstoqueResponse(BaseModel):
    produto_sku: str
    localizacao_id: int
    saldo: int