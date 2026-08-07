from pydantic import BaseModel, Field


class FornecedorCreate(BaseModel):

    nome: str = Field(
        ...,
        min_length=2,
        max_length=150,
    )


class FornecedorUpdate(BaseModel):

    nome: str = Field(
        ...,
        min_length=2,
        max_length=150,
    )

    ativo: bool


class FornecedorResponse(BaseModel):

    id: int
    nome: str
    ativo: bool

    class Config:
        from_attributes = True