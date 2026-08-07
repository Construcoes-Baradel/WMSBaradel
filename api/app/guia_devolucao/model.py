from enum import Enum

from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    Enum as SqlEnum,
    ForeignKey,
    Integer,
    String,
)

from sqlalchemy.orm import relationship

from app.core.audit import AuditMixin
from app.core.database import Base


class StatusGuiaDevolucao(str, Enum):
    PENDENTE = "PENDENTE"
    ENVIADA = "ENVIADA"
    FINALIZADA = "FINALIZADA"
    CANCELADA = "CANCELADA"


class GuiaDevolucao(Base, AuditMixin):
    __tablename__ = "guia_devolucao"

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    numero = Column(
        String(6),
        unique=True,
        nullable=True,
    )

    fornecedor_id = Column(
        Integer,
        ForeignKey("fornecedor.id"),
        nullable=False,
        index=True,
    )

    status = Column(
        SqlEnum(StatusGuiaDevolucao),
        nullable=False,
        default=StatusGuiaDevolucao.PENDENTE,
    )

    observacao = Column(
        String(255),
        nullable=True,
    )

    data_envio = Column(
        DateTime,
        nullable=True,
    )

    nf_devolucao = Column(
        String(50),
        nullable=True,
    )

    protocolo = Column(
        String(100),
        nullable=True,
    )

    arquivo_pdf = Column(
        String(255),
        nullable=True,
    )

    ativo = Column(
        Boolean,
        default=True,
        nullable=False,
    )

    fornecedor = relationship(
        "Fornecedor",
        back_populates="guias_devolucao",
    )   

    trocas = relationship(
        "TrocaDevolucao",
        back_populates="guia",
    )