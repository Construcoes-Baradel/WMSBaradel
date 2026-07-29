from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey,
    DateTime,
    func,
)

from app.core.database import Base


class MovimentacaoEstoque(Base):
    __tablename__ = "movimentacao_estoque"

    id = Column(Integer, primary_key=True, index=True)

    produto_sku = Column(
        String(100),
        ForeignKey("produto.sku"),
        nullable=False,
        index=True,
    )

    localizacao_id = Column(
        Integer,
        ForeignKey("localizacao.id"),
        nullable=False,
        index=True,
    )

    tipo_movimentacao = Column(
        String(30),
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

    usuario = Column(
        String(100),
        nullable=True,
    )

    created_at = Column(
        DateTime,
        server_default=func.now(),
        nullable=False,
    )