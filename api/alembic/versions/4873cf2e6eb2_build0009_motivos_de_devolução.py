"""BUILD0009 - Motivos de devolução

Revision ID: 4873cf2e6eb2
Revises: 3e77f7fa49ee
Create Date: 2026-08-05 17:50:18.940850

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "4873cf2e6eb2"
down_revision: Union[str, Sequence[str], None] = "3e77f7fa49ee"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "motivo_devolucao",
        sa.Column(
            "id",
            sa.Integer(),
            autoincrement=True,
            nullable=False,
        ),
        sa.Column(
            "descricao",
            sa.String(length=150),
            nullable=False,
        ),
        sa.Column(
            "ativo",
            sa.Boolean(),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id"),
    )

    op.create_index(
        op.f("ix_motivo_devolucao_descricao"),
        "motivo_devolucao",
        ["descricao"],
        unique=True,
    )


def downgrade() -> None:
    op.drop_index(
        op.f("ix_motivo_devolucao_descricao"),
        table_name="motivo_devolucao",
    )

    op.drop_table("motivo_devolucao")