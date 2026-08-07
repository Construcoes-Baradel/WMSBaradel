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


class StatusTrocaDevolucao(str, Enum):
    PENDENTE = "PENDENTE"
    EM_GUIA = "EM_GUIA"
    FINALIZADO = "FINALIZADO"
    CANCELADO = "CANCELADO"


class TrocaDevolucao(Base, AuditMixin):
    __tablename__ = "troca_devolucao"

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

    fornecedor_id = Column(
        Integer,
        ForeignKey("fornecedor.id"),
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

    quantidade_atendida = Column(
        Integer,
        nullable=False,
        default=0,
    )

    quantidade_pendente = Column(
        Integer,
        nullable=False,
    )

    marca = Column(
        String(100),
        nullable=False,
    )

    observacao = Column(
        String(255),
        nullable=True,
    )

    status = Column(
        SqlEnum(StatusTrocaDevolucao),
        nullable=False,
        default=StatusTrocaDevolucao.PENDENTE,
    )

    ativo = Column(
        Boolean,
        default=True,
        nullable=False,
    )

    produto = relationship(
        "Produto",
        back_populates="trocas_devolucao",
    )

    fornecedor = relationship(
        "Fornecedor",
        back_populates="trocas_devolucao",
    )

    motivo = relationship(
        "MotivoDevolucao",
        back_populates="trocas_devolucao",
    )

    usuario = relationship(
        "Usuario",
        back_populates="trocas_devolucao",
    )

    guia_id = Column(
        Integer,
        ForeignKey("guia_devolucao.id"),
        nullable=True,
        index=True,
    )

    guia = relationship(
        "GuiaDevolucao",
        back_populates="trocas",
    )