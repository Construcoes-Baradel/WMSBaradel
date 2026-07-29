from sqlalchemy import Boolean, Column, DateTime, String
from sqlalchemy.sql import func

from app.core.database import Base

from app.core.audit import AuditMixin


class Produto(Base, AuditMixin):
    __tablename__ = "produto"

    sku = Column(String(100), primary_key=True)
    codigo_barras = Column(String(50), unique=True, nullable=True)
    descricao = Column(String(255), nullable=False)
    marca = Column(String(100), nullable=True)
    unidade = Column(String(20), nullable=False)
    ativo = Column(Boolean, default=True, nullable=False)

    data_importacao = Column(
        DateTime,
        server_default=func.now(),
        nullable=False,
    )