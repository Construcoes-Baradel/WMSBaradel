from sqlalchemy import create_engine, text
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app.core.config import config

URL_BANCO = (
    f"mysql+pymysql://{config.db_user}:"
    f"{config.db_password}@"
    f"{config.db_host}:"
    f"{config.db_port}/"
    f"{config.db_name}"
)

engine = create_engine(URL_BANCO)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)


class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def testar_conexao():
    with engine.connect() as conexao:
        resultado = conexao.execute(text("SELECT VERSION();"))
        return resultado.scalar()