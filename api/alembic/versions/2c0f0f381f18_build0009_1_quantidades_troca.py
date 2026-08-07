"""BUILD0009.1 - Quantidades troca

Revision ID: 2c0f0f381f18
Revises: 38b66e1f3736
Create Date: 2026-08-06 13:08:16.478293

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = "2c0f0f381f18"
down_revision: Union[str, Sequence[str], None] = "38b66e1f3736"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:

    op.add_column(
        "troca_devolucao",
        sa.Column(
            "quantidade_atendida",
            sa.Integer(),
            nullable=False,
            server_default="0",
        ),
    )

    op.add_column(
        "troca_devolucao",
        sa.Column(
            "quantidade_pendente",
            sa.Integer(),
            nullable=False,
            server_default="0",
        ),
    )

    # Inicializa registros existentes
    op.execute("""
        UPDATE troca_devolucao
        SET quantidade_pendente = quantidade
    """)

    # Remove o default apenas para novos registros
    op.alter_column(
        "troca_devolucao",
        "quantidade_atendida",
        server_default=None,
    )

    op.alter_column(
        "troca_devolucao",
        "quantidade_pendente",
        server_default=None,
    )


def downgrade() -> None:

    op.drop_column(
        "troca_devolucao",
        "quantidade_pendente",
    )

    op.drop_column(
        "troca_devolucao",
        "quantidade_atendida",
    )