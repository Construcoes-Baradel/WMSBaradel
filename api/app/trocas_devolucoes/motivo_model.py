from sqlalchemy import Boolean, Column, Integer, String

from app.core.audit import AuditMixin
from app.core.database import Base

from app.trocas_devolucoes.troca_model import TrocaDevolucao

from sqlalchemy.orm import relationship

class MotivoDevolucao(Base, AuditMixin):
    __tablename__ = "motivo_devolucao"

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    descricao = Column(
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
        back_populates="motivo",
    )