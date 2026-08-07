from enum import Enum

from sqlalchemy import (
    Boolean,
    Column,
    Enum as SqlEnum,
    ForeignKey,
    Integer,
    String,
)

from sqlalchemy.orm import relationship

from app.core.audit import AuditMixin
from app.core.database import Base


class StatusFilaTroca(str, Enum):
    PENDENTE = "PENDENTE"
    EM_GUIA = "EM_GUIA"
    FINALIZADO = "FINALIZADO"
    CANCELADO = "CANCELADO"


class FilaTrocaReparo(Base, AuditMixin):
    __tablename__ = "fila_troca_reparo"

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    produto_sku = Column(
        String(100),
        ForeignKey("produto.sku"),
        nullable=False,
        index=True,
    )

    motivo_id = Column(
        Integer,
        ForeignKey("motivo_devolucao.id"),
        nullable=False,
        index=True,
    )

    usuario_id = Column(
        Integer,
        ForeignKey("usuario.id"),
        nullable=False,
    )

    quantidade = Column(
        Integer,
        nullable=False,
    )

    observacao = Column(
        String(255),
        nullable=True,
    )

    status = Column(
        SqlEnum(StatusFilaTroca),
        nullable=False,
        default=StatusFilaTroca.PENDENTE,
    )

    guia_troca_id = Column(
        Integer,
        ForeignKey("guia_troca.id"),
        nullable=True,
    )

    ativo = Column(
        Boolean,
        default=True,
        nullable=False,
    )

    produto = relationship("Produto")

    motivo = relationship("MotivoDevolucao")

    usuario = relationship("Usuario")