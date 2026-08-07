from logging.config import fileConfig

from alembic import context
from sqlalchemy import engine_from_config, pool

from app.core.database import Base, URL_BANCO

from app.usuario.model import Usuario

from app.produto.model import Produto
from app.localizacao.model import Localizacao
from app.produto_localizacao.model import ProdutoLocalizacao

from app.movimentacao.model import MovimentacaoEstoque

from app.inventario.model import Inventario
from app.inventario.item_model import InventarioItem
from app.inventario.contagem_model import InventarioContagem

from app.fornecedor.model import Fornecedor
from app.trocas_devolucoes.motivo_model import MotivoDevolucao
from app.trocas_devolucoes.troca_model import TrocaDevolucao

from app.guia_devolucao.model import GuiaDevolucao

config = context.config

# Utiliza a mesma URL da aplicação
config.set_main_option("sqlalchemy.url", URL_BANCO)

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Metadata utilizada pelo Alembic
target_metadata = Base.metadata


def run_migrations_offline() -> None:
    """Executa migrações sem conexão com o banco."""

    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        compare_type=True,
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Executa migrações com conexão ao banco."""

    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()