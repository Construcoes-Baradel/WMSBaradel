from typing import TYPE_CHECKING

from sqlalchemy import (
    Column,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
)
from sqlalchemy.orm import relationship

from app.core.audit import AuditMixin
from app.core.database import Base

if TYPE_CHECKING:
    from app.usuario.model import Usuario
    from app.inventario.item_model import InventarioItem


class Inventario(Base, AuditMixin):
    __tablename__ = "inventario"

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    codigo = Column(
        String(30),
        nullable=False,
        unique=True,
        index=True,
    )

    descricao = Column(
        String(255),
        nullable=False,
    )

    status = Column(
            String(30),
            nullable=False,
            default="PENDENTE",
        )

    tipo = Column(
        String(20),
        nullable=False,
        default="GERAL",
    )

    usuario_abertura_id = Column(
        Integer,
        ForeignKey("usuario.id"),
        nullable=False,
    )

    usuario_fechamento_id = Column(
        Integer,
        ForeignKey("usuario.id"),
        nullable=True,
    )

    data_abertura = Column(
        DateTime,
        nullable=False,
    )

    data_fechamento = Column(
        DateTime,
        nullable=True,
    )

    observacao = Column(
        Text,
        nullable=True,
    )

    usuario_abertura = relationship(
        "Usuario",
        foreign_keys=[usuario_abertura_id],
    )

    usuario_fechamento = relationship(
        "Usuario",
        foreign_keys=[usuario_fechamento_id],
    )

    itens = relationship(
        "InventarioItem",
        back_populates="inventario",
        cascade="all, delete-orphan",
    )