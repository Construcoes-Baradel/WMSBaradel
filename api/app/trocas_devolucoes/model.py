from enum import Enum

from sqlalchemy import (
    Column,
    Enum as SqlEnum,
    ForeignKey,
    Integer,
    Numeric,
    String,
)

from sqlalchemy.orm import relationship

from app.core.audit import AuditMixin
from app.core.database import Base


class StatusGuiaTroca(str, Enum):
    EM_PREPARACAO = "EM_PREPARACAO"
    AGUARDANDO_COLETA = "AGUARDANDO_COLETA"
    COLETADO = "COLETADO"
    EM_RESOLUCAO = "EM_RESOLUCAO"
    FINALIZADO = "FINALIZADO"
    CANCELADO = "CANCELADO"


class TipoResolucao(str, Enum):
    TROCA = "TROCA"
    CREDITO = "CREDITO"
    ABATIMENTO = "ABATIMENTO"
    REPARO = "REPARO"


class GuiaTroca(Base, AuditMixin):
    __tablename__ = "guia_troca"

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    numero = Column(
        String(20),
        unique=True,
        nullable=False,
        index=True,
    )

    fornecedor_id = Column(
        Integer,
        ForeignKey("fornecedor.id"),
        nullable=False,
    )

    usuario_id = Column(
        Integer,
        ForeignKey("usuario.id"),
        nullable=False,
    )

    status = Column(
        SqlEnum(StatusGuiaTroca),
        nullable=False,
        default=StatusGuiaTroca.EM_PREPARACAO,
    )

    tipo_resolucao = Column(
        SqlEnum(TipoResolucao),
        nullable=True,
    )

    valor_resolucao = Column(
        Numeric(12, 2),
        nullable=True,
    )

    observacao = Column(
        String(500),
        nullable=True,
    )

    fornecedor = relationship("Fornecedor")

    usuario = relationship("Usuario")

    itens = relationship(
        "GuiaTrocaItem",
        back_populates="guia",
        cascade="all, delete-orphan",
    )