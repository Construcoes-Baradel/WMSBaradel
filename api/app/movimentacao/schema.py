from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict

from app.core.enums.tipo_movimentacao import TipoMovimentacao


class MovimentacaoBase(BaseModel):
    produto_sku: str
    localizacao_id: int
    tipo_movimentacao: TipoMovimentacao
    quantidade: int
    observacao: Optional[str] = None
    usuario: Optional[str] = None


class MovimentacaoCreate(MovimentacaoBase):
    pass


class MovimentacaoResponse(MovimentacaoBase):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)