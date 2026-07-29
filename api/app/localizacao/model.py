from sqlalchemy import Boolean, Enum, String
from sqlalchemy.orm import Mapped, mapped_column

from app.core.audit import AuditMixin
from app.core.database import Base
from app.core.enums import TipoEstoque


class Localizacao(Base, AuditMixin):
    __tablename__ = "localizacao"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    codigo: Mapped[str] = mapped_column(
        String(6),
        unique=True,
        index=True,
        nullable=False,
    )

    tipo: Mapped[TipoEstoque] = mapped_column(
        Enum(TipoEstoque),
        nullable=False,
    )

    ativo: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
    )