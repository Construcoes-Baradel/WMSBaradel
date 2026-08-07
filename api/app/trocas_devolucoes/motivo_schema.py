from pydantic import BaseModel, Field


class MotivoCreate(BaseModel):

    descricao: str = Field(
        ...,
        min_length=2,
        max_length=150,
    )


class MotivoUpdate(BaseModel):

    descricao: str = Field(
        ...,
        min_length=2,
        max_length=150,
    )

    ativo: bool


class MotivoResponse(BaseModel):

    id: int
    descricao: str
    ativo: bool

    class Config:
        from_attributes = True