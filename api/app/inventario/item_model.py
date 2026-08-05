from typing import TYPE_CHECKING

from sqlalchemy import (
    Column,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
    Boolean,
)
from sqlalchemy.orm import relationship

from app.core.audit import AuditMixin
from app.core.database import Base

if TYPE_CHECKING:
    from app.inventario.model import Inventario
    from app.inventario.contagem_model import InventarioContagem
    from app.produto_localizacao.model import ProdutoLocalizacao
    from app.usuario.model import Usuario


class InventarioItem(Base, AuditMixin):
    __tablename__ = "inventario_item"

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    inventario_id = Column(
        Integer,
        ForeignKey("inventario.id"),
        nullable=False,
    )

    ordem_contagem = Column(
        Integer,
        nullable=False,
    )

    produto_localizacao_id = Column(
        Integer,
        ForeignKey("produto_localizacao.id"),
        nullable=False,
    )

    produto_sku = Column(
        String(100),
        nullable=False,
        index=True,
    )

    descricao_produto = Column(
        String(255),
        nullable=False,
    )

    localizacao_codigo = Column(
        String(50),
        nullable=False,
        index=True,
    )

    quantidade_esperada = Column(
        Integer,
        nullable=False,
    )

    quantidade_contada = Column(
        Integer,
        nullable=True,
    )

    divergencia = Column(
        Integer,
        nullable=True,
    )

    status = Column(
        String(20),
        nullable=False,
        default="PENDENTE",
    )

    resultado = Column(
        String(20),
        nullable=True,
    )

    contagem_valida = Column(
        String(20),
        nullable=True,
    )

    necessita_recontagem = Column(
        Boolean,
        nullable=False,
        default=False,
    )

    recontagem_finalizada = Column(
        Boolean,
        nullable=False,
        default=False,
    )

    ajuste_aplicado = Column(
        Boolean,
        nullable=False,
        default=False,
    )

    usuario_contagem_id = Column(
        Integer,
        ForeignKey("usuario.id"),
        nullable=True,
    )

    usuario_aprovacao_id = Column(
        Integer,
        ForeignKey("usuario.id"),
        nullable=True,
    )

    aprovado_em = Column(
        DateTime,
        nullable=True,
    )

    contado_em = Column(
        DateTime,
        nullable=True,
    )

    observacao = Column(
        Text,
        nullable=True,
    )

    # ==========================
    # RELACIONAMENTOS
    # ==========================

    inventario = relationship(
        "Inventario",
        back_populates="itens",
    )

    produto_localizacao = relationship(
        "ProdutoLocalizacao",
    )

    usuario_contagem = relationship(
        "Usuario",
        foreign_keys=[usuario_contagem_id],
    )

    usuario_aprovacao = relationship(
        "Usuario",
        foreign_keys=[usuario_aprovacao_id],
    )

    contagens = relationship(
        "InventarioContagem",
        back_populates="inventario_item",
        cascade="all, delete-orphan",
    )