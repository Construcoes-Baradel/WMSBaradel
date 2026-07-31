from pydantic import BaseModel


class SaldoEstoqueResponse(BaseModel):
    produto_sku: str
    localizacao_codigo: str
    saldo: int