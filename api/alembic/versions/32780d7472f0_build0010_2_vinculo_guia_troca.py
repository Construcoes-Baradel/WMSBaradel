"""BUILD0010.2 - Vinculo guia troca

Revision ID: 32780d7472f0
Revises: db37ad409be7
Create Date: 2026-08-06 13:58:22.989775

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "32780d7472f0"
down_revision: Union[str, Sequence[str], None] = "db37ad409be7"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""

    op.add_column(
        "troca_devolucao",
        sa.Column(
            "guia_id",
            sa.Integer(),
            nullable=True,
        ),
    )

    op.create_index(
        "ix_troca_devolucao_guia_id",
        "troca_devolucao",
        ["guia_id"],
    )

    op.create_foreign_key(
        "fk_troca_devolucao_guia",
        "troca_devolucao",
        "guia_devolucao",
        ["guia_id"],
        ["id"],
    )


def downgrade() -> None:
    """Downgrade schema."""

    op.drop_constraint(
        "fk_troca_devolucao_guia",
        "troca_devolucao",
        type_="foreignkey",
    )

    op.drop_index(
        "ix_troca_devolucao_guia_id",
        table_name="troca_devolucao",
    )

    op.drop_column(
        "troca_devolucao",
        "guia_id",
    )