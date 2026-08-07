from datetime import datetime

from pydantic import BaseModel, Field

from app.guia_devolucao.model import StatusGuiaDevolucao

from app.trocas_devolucoes.troca_schema import TrocaDevolucaoResponse


class GuiaDevolucaoCreate(BaseModel):

    fornecedor_id: int = Field(
        ...,
        gt=0,
    )

    observacao: str | None = Field(
        default=None,
        max_length=255,
    )


class GuiaDevolucaoUpdate(BaseModel):

    observacao: str | None = Field(
        default=None,
        max_length=255,
    )

    nf_devolucao: str | None = Field(
        default=None,
        max_length=50,
    )

    protocolo: str | None = Field(
        default=None,
        max_length=100,
    )

    arquivo_pdf: str | None = Field(
        default=None,
        max_length=255,
    )


class FornecedorResumo(BaseModel):

    id: int
    nome: str

    class Config:
        from_attributes = True


class GuiaDevolucaoResponse(BaseModel):

    id: int

    numero: str | None

    status: StatusGuiaDevolucao

    observacao: str | None

    data_envio: datetime | None

    nf_devolucao: str | None

    protocolo: str | None

    arquivo_pdf: str | None

    created_at: datetime

    fornecedor: FornecedorResumo

    trocas: list[TrocaDevolucaoResponse] = []

    class Config:
        from_attributes = True

class GuiaAdicionarTroca(BaseModel):

    troca_id: int = Field(
        ...,
        gt=0,
    )