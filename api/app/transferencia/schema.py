from typing import Optional

from pydantic import BaseModel, Field


class TransferenciaCreate(BaseModel):
    produto_sku: str = Field(..., min_length=1, max_length=100)
    localizacao_origem_codigo: str = Field(..., min_length=1, max_length=100)
    localizacao_destino_codigo: str = Field(..., min_length=1, max_length=100)
    quantidade: int = Field(..., gt=0)
    observacao: Optional[str] = None
    usuario: Optional[str] = None

class TransferenciaResponse(BaseModel):
    mensagem: str
    movimentacao_saida_id: int
    movimentacao_entrada_id: int