from typing import Optional

from pydantic import BaseModel, Field


class ExpedicaoCreate(BaseModel):
    produto_sku: str = Field(..., min_length=1, max_length=100)
    localizacao_codigo: str = Field(..., min_length=1, max_length=100)
    quantidade: int = Field(..., gt=0)
    observacao: Optional[str] = None
    usuario: Optional[str] = None
    
class ExpedicaoResponse(BaseModel):
    mensagem: str
    movimentacao_id: int