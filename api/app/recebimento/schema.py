from pydantic import BaseModel, Field


class RecebimentoCreate(BaseModel):

    produto_sku: str = Field(
        ...,
        min_length=1,
        max_length=100,
    )

    localizacao_codigo: str = Field(
        ...,
        min_length=1,
        max_length=50,
    )

    quantidade: int = Field(
        ...,
        gt=0,
    )

    observacao: str | None = Field(
        default=None,
        max_length=255,
    )


class RecebimentoResponse(BaseModel):

    mensagem: str
    movimentacao_id: int