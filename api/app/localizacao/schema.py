from pydantic import BaseModel, ConfigDict

from app.core.enums import TipoEstoque


class LocalizacaoBase(BaseModel):
    codigo: str
    tipo: TipoEstoque
    ativo: bool = True


class LocalizacaoCreate(LocalizacaoBase):
    pass


class LocalizacaoUpdate(BaseModel):
    codigo: str | None = None
    tipo: TipoEstoque | None = None
    ativo: bool | None = None


class LocalizacaoResponse(LocalizacaoBase):
    id: int

    model_config = ConfigDict(from_attributes=True)