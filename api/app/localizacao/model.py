from typing import TYPE_CHECKING

from sqlalchemy import Boolean, Column, Enum, Integer, String
from sqlalchemy.orm import relationship

from app.core.audit import AuditMixin
from app.core.database import Base
from app.core.enums import TipoEstoque

if TYPE_CHECKING:
    from app.produto_localizacao.model import ProdutoLocalizacao


class Localizacao(Base, AuditMixin):
    __tablename__ = "localizacao"

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    codigo = Column(
        String(6),
        unique=True,
        index=True,
        nullable=False,
    )

    tipo = Column(
        Enum(TipoEstoque),
        nullable=False,
    )

    ativo = Column(
        Boolean,
        default=True,
        nullable=False,
    )

    produtos = relationship(
        "ProdutoLocalizacao",
        back_populates="localizacao",
        cascade="all, delete-orphan",
    )