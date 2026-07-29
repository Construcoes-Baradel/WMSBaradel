from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ProdutoLocalizacaoBase(BaseModel):
    produto_sku: str
    localizacao_id: int
    quantidade: int


class ProdutoLocalizacaoCreate(ProdutoLocalizacaoBase):
    pass


class ProdutoLocalizacaoResponse(ProdutoLocalizacaoBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True,
    )