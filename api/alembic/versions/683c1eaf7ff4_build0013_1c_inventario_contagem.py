"""BUILD0013.1C - inventario_contagem

Revision ID: 683c1eaf7ff4
Revises: e9a3d5a361ee
Create Date: 2026-08-03 11:09:18.042800
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "683c1eaf7ff4"
down_revision: Union[str, Sequence[str], None] = "e9a3d5a361ee"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:

    op.create_table(
        "inventario_contagem",

        sa.Column(
            "id",
            sa.Integer(),
            autoincrement=True,
            nullable=False,
        ),

        sa.Column(
            "inventario_item_id",
            sa.Integer(),
            nullable=False,
        ),

        sa.Column(
            "usuario_id",
            sa.Integer(),
            nullable=False,
        ),

        sa.Column(
            "quantidade",
            sa.Integer(),
            nullable=False,
        ),

        sa.Column(
            "tipo",
            sa.String(length=20),
            nullable=False,
            server_default="PRIMEIRA",
        ),

        sa.Column(
            "origem",
            sa.String(length=20),
            nullable=False,
            server_default="WEB",
        ),

        sa.Column(
            "observacao",
            sa.Text(),
            nullable=True,
        ),

        sa.Column(
            "data_contagem",
            sa.DateTime(),
            server_default=sa.text("now()"),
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

        sa.ForeignKeyConstraint(
            ["inventario_item_id"],
            ["inventario_item.id"],
        ),

        sa.ForeignKeyConstraint(
            ["usuario_id"],
            ["usuario.id"],
        ),

        sa.PrimaryKeyConstraint("id"),
    )

    op.create_index(
        "ix_inv_contagem_item",
        "inventario_contagem",
        ["inventario_item_id"],
    )

    op.create_index(
        "ix_inv_contagem_usuario",
        "inventario_contagem",
        ["usuario_id"],
    )

    op.create_index(
        "ix_inv_contagem_tipo",
        "inventario_contagem",
        ["tipo"],
    )

    op.create_index(
        "ix_inv_contagem_origem",
        "inventario_contagem",
        ["origem"],
    )

    op.create_index(
        "ix_inv_contagem_data",
        "inventario_contagem",
        ["data_contagem"],
    )


def downgrade() -> None:

    op.drop_index(
        "ix_inv_contagem_data",
        table_name="inventario_contagem",
    )

    op.drop_index(
        "ix_inv_contagem_origem",
        table_name="inventario_contagem",
    )

    op.drop_index(
        "ix_inv_contagem_tipo",
        table_name="inventario_contagem",
    )

    op.drop_index(
        "ix_inv_contagem_usuario",
        table_name="inventario_contagem",
    )

    op.drop_index(
        "ix_inv_contagem_item",
        table_name="inventario_contagem",
    )

    op.drop_table("inventario_contagem")