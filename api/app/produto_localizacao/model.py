from typing import TYPE_CHECKING

from sqlalchemy import (
    Column,
    ForeignKey,
    Integer,
    UniqueConstraint,
)
from sqlalchemy.orm import relationship

from app.core.audit import AuditMixin
from app.core.database import Base

if TYPE_CHECKING:
    from app.localizacao.model import Localizacao
    from app.produto.model import Produto


class ProdutoLocalizacao(Base, AuditMixin):
    __tablename__ = "produto_localizacao"

    __table_args__ = (
        UniqueConstraint(
            "produto_sku",
            "localizacao_id",
            name="uq_produto_localizacao",
        ),
    )

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    produto_sku = Column(
        ForeignKey("produto.sku"),
        nullable=False,
        index=True,
    )

    localizacao_id = Column(
        ForeignKey("localizacao.id"),
        nullable=False,
        index=True,
    )

    quantidade = Column(
        Integer,
        nullable=False,
        default=0,
    )

    produto = relationship(
        "Produto",
        back_populates="localizacoes",
    )

    localizacao = relationship(
        "Localizacao",
        back_populates="produtos",
    )