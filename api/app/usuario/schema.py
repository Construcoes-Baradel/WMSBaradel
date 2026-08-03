from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field, ConfigDict


class UsuarioCreate(BaseModel):
    nome: str = Field(..., min_length=3, max_length=150)
    login: str = Field(..., min_length=3, max_length=100)
    senha: str = Field(..., min_length=6, max_length=100)
    administrador: bool = False


class UsuarioUpdate(BaseModel):
    nome: Optional[str] = Field(None, min_length=3, max_length=150)
    senha: Optional[str] = Field(None, min_length=6, max_length=100)
    ativo: Optional[bool] = None
    administrador: Optional[bool] = None


class UsuarioResponse(BaseModel):
    id: int
    nome: str
    login: str
    ativo: bool
    administrador: bool
    criado_em: datetime
    atualizado_em: datetime

    model_config = ConfigDict(from_attributes=True)