from typing import TYPE_CHECKING

from sqlalchemy import Boolean, Column, Integer, String
from sqlalchemy.orm import relationship

from app.core.audit import AuditMixin
from app.core.database import Base

if TYPE_CHECKING:
    from app.trocas_devolucoes.troca_model import TrocaDevolucao


class Fornecedor(Base, AuditMixin):
    __tablename__ = "fornecedor"

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    nome = Column(
        String(150),
        unique=True,
        nullable=False,
        index=True,
    )

    ativo = Column(
        Boolean,
        default=True,
        nullable=False,
    )

    trocas_devolucao = relationship(
        "TrocaDevolucao",
        back_populates="fornecedor",
    )

    guias_devolucao = relationship(
        "GuiaDevolucao",
        back_populates="fornecedor",
    )