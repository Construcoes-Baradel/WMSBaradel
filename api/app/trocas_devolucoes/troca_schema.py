from pydantic import BaseModel, Field
from datetime import datetime

from app.trocas_devolucoes.troca_model import StatusTrocaDevolucao


class TrocaDevolucaoCreate(BaseModel):

    marca: str = Field(
        ...,
        min_length=2,
        max_length=100,
    )

    produto_sku: str = Field(
        ...,
        min_length=1,
        max_length=100,
    )

    fornecedor_id: int = Field(
        ...,
        gt=0,
    )

    motivo_id: int = Field(
        ...,
        gt=0,
    )

    quantidade: int = Field(
        ...,
        gt=0,
    )

    observacao: str | None = Field(
        default=None,
        max_length=255,
    )


from datetime import datetime

class FornecedorResumo(BaseModel):
    id: int
    nome: str

    class Config:
        from_attributes = True


class MotivoResumo(BaseModel):
    id: int
    descricao: str

    class Config:
        from_attributes = True


class UsuarioResumo(BaseModel):
    id: int
    nome: str

    class Config:
        from_attributes = True


class ProdutoResumo(BaseModel):
    sku: str
    descricao: str

    class Config:
        from_attributes = True

class TrocaDevolucaoResponse(BaseModel):

    id: int

    guia_id: int | None

    marca: str

    quantidade: int

    quantidade_atendida: int

    quantidade_pendente: int

    observacao: str | None

    status: StatusTrocaDevolucao

    created_at: datetime

    produto: ProdutoResumo

    fornecedor: FornecedorResumo

    motivo: MotivoResumo

    usuario: UsuarioResumo

    class Config:
        from_attributes = True

class AtenderTrocaRequest(BaseModel):

    quantidade: int = Field(
        ...,
        gt=0,
    )