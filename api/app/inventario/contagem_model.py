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
from sqlalchemy.sql import func

from app.core.audit import AuditMixin
from app.core.database import Base

if TYPE_CHECKING:
    from app.inventario.item_model import InventarioItem
    from app.usuario.model import Usuario


class InventarioContagem(Base, AuditMixin):
    __tablename__ = "inventario_contagem"

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    inventario_item_id = Column(
        Integer,
        ForeignKey("inventario_item.id"),
        nullable=False,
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

    tipo = Column(
        String(20),
        nullable=False,
        default="PRIMEIRA",
    )

    origem = Column(
        String(20),
        nullable=False,
        default="WEB",
    )

    observacao = Column(
        Text,
        nullable=True,
    )

    data_contagem = Column(
        DateTime,
        server_default=func.now(),
        nullable=False,
    )

    inventario_item = relationship(
        "InventarioItem",
        back_populates="contagens",
    )

    usuario = relationship(
        "Usuario",
    )