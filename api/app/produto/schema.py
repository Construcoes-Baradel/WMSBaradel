from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ProdutoCreate(BaseModel):
    sku: str
    codigo_barras: str | None = None
    descricao: str
    marca: str | None = None
    unidade: str
    ativo: bool = True


class ProdutoUpdate(BaseModel):
    codigo_barras: str | None = None
    descricao: str
    marca: str | None = None
    unidade: str
    ativo: bool


class ProdutoResponse(BaseModel):
    sku: str
    codigo_barras: str | None
    descricao: str
    marca: str | None
    unidade: str
    ativo: bool
    data_importacao: datetime

    model_config = ConfigDict(from_attributes=True)