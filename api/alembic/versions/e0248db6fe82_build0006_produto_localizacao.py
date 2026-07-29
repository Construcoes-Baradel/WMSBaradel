"""build0006_produto_localizacao

Revision ID: e0248db6fe82
Revises: f1134878fbb4
Create Date: 2026-07-29 13:57:42.518406

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e0248db6fe82'
down_revision: Union[str, Sequence[str], None] = 'f1134878fbb4'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""

    op.create_table(
        "produto_localizacao",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("produto_sku", sa.String(length=100), nullable=False),
        sa.Column("localizacao_id", sa.Integer(), nullable=False),
        sa.Column("quantidade", sa.Integer(), nullable=False),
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
        sa.ForeignKeyConstraint(["localizacao_id"], ["localizacao.id"]),
        sa.ForeignKeyConstraint(["produto_sku"], ["produto.sku"]),
        sa.PrimaryKeyConstraint("id"),
    )

    op.create_index(
        "ix_produto_localizacao_produto_sku",
        "produto_localizacao",
        ["produto_sku"],
    )

    op.create_index(
        "ix_produto_localizacao_localizacao_id",
        "produto_localizacao",
        ["localizacao_id"],
    )


def downgrade() -> None:
    """Downgrade schema."""

    op.drop_index(
        "ix_produto_localizacao_localizacao_id",
        table_name="produto_localizacao",
    )

    op.drop_index(
        "ix_produto_localizacao_produto_sku",
        table_name="produto_localizacao",
    )

    op.drop_table("produto_localizacao")
