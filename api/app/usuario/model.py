from sqlalchemy import Boolean, Column, DateTime, Integer, String
from sqlalchemy.sql import func

from app.core.database import Base

from typing import TYPE_CHECKING

from sqlalchemy.orm import relationship

if TYPE_CHECKING:
    from app.trocas_devolucoes.troca_model import TrocaDevolucao


class Usuario(Base):
    __tablename__ = "usuario"

    id = Column(Integer, primary_key=True, index=True)

    nome = Column(String(150), nullable=False)

    login = Column(
        String(100),
        unique=True,
        nullable=False,
        index=True,
    )

    senha_hash = Column(
        String(255),
        nullable=False,
    )

    ativo = Column(
        Boolean,
        nullable=False,
        default=True,
    )

    administrador = Column(
        Boolean,
        nullable=False,
        default=False,
    )

    criado_em = Column(
        DateTime,
        server_default=func.now(),
        nullable=False,
    )

    atualizado_em = Column(
        DateTime,
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )

    trocas_devolucao = relationship(
        "TrocaDevolucao",
        back_populates="usuario",
    )