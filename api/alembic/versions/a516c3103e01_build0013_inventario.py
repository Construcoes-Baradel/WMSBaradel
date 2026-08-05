"""BUILD0013 - Inventario

Revision ID: a516c3103e01
Revises: 0e548354ce68
Create Date: 2026-08-03 10:38:52.326270
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "a516c3103e01"
down_revision: Union[str, Sequence[str], None] = "0e548354ce68"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:

    op.create_table(
        "inventario",

        sa.Column(
            "id",
            sa.Integer(),
            autoincrement=True,
            nullable=False,
        ),

        sa.Column(
            "codigo",
            sa.String(length=30),
            nullable=False,
        ),

        sa.Column(
            "descricao",
            sa.String(length=255),
            nullable=False,
        ),

        sa.Column(
            "status",
            sa.String(length=20),
            nullable=False,
            server_default="ABERTO",
        ),

        sa.Column(
            "tipo",
            sa.String(length=20),
            nullable=False,
            server_default="GERAL",
        ),

        sa.Column(
            "usuario_abertura_id",
            sa.Integer(),
            nullable=False,
        ),

        sa.Column(
            "usuario_fechamento_id",
            sa.Integer(),
            nullable=True,
        ),

        sa.Column(
            "data_abertura",
            sa.DateTime(),
            server_default=sa.text("now()"),
            nullable=False,
        ),

        sa.Column(
            "data_fechamento",
            sa.DateTime(),
            nullable=True,
        ),

        sa.Column(
            "observacao",
            sa.Text(),
            nullable=True,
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
            ["usuario_abertura_id"],
            ["usuario.id"],
        ),

        sa.ForeignKeyConstraint(
            ["usuario_fechamento_id"],
            ["usuario.id"],
        ),

        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("codigo"),
    )

    op.create_index(
        "ix_inventario_codigo",
        "inventario",
        ["codigo"],
        unique=True,
    )

    op.create_index(
        "ix_inventario_status",
        "inventario",
        ["status"],
    )


def downgrade() -> None:

    op.drop_index(
        "ix_inventario_status",
        table_name="inventario",
    )

    op.drop_index(
        "ix_inventario_codigo",
        table_name="inventario",
    )

    op.drop_table("inventario")