"""BUILD0013.1B - inventario_item

Revision ID: e9a3d5a361ee
Revises: a516c3103e01
Create Date: 2026-08-03 11:07:30.443223
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "e9a3d5a361ee"
down_revision: Union[str, Sequence[str], None] = "a516c3103e01"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:

    op.create_table(
        "inventario_item",

        sa.Column(
            "id",
            sa.Integer(),
            autoincrement=True,
            nullable=False,
        ),

        sa.Column(
            "inventario_id",
            sa.Integer(),
            nullable=False,
        ),

        sa.Column(
            "ordem_contagem",
            sa.Integer(),
            nullable=False,
        ),

        sa.Column(
            "produto_localizacao_id",
            sa.Integer(),
            nullable=False,
        ),

        sa.Column(
            "produto_sku",
            sa.String(length=100),
            nullable=False,
        ),

        sa.Column(
            "descricao_produto",
            sa.String(length=255),
            nullable=False,
        ),

        sa.Column(
            "localizacao_codigo",
            sa.String(length=50),
            nullable=False,
        ),

        sa.Column(
            "quantidade_esperada",
            sa.Integer(),
            nullable=False,
        ),

        sa.Column(
            "quantidade_contada",
            sa.Integer(),
            nullable=True,
        ),

        sa.Column(
            "divergencia",
            sa.Integer(),
            nullable=True,
        ),

        sa.Column(
            "status",
            sa.String(length=20),
            nullable=False,
            server_default="PENDENTE",
        ),

        sa.Column(
            "usuario_contagem_id",
            sa.Integer(),
            nullable=True,
        ),

        sa.Column(
            "contado_em",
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
            ["inventario_id"],
            ["inventario.id"],
        ),

        sa.ForeignKeyConstraint(
            ["produto_localizacao_id"],
            ["produto_localizacao.id"],
        ),

        sa.ForeignKeyConstraint(
            ["usuario_contagem_id"],
            ["usuario.id"],
        ),

        sa.PrimaryKeyConstraint("id"),
    )

    op.create_index(
        "ix_inv_item_inventario",
        "inventario_item",
        ["inventario_id"],
    )

    op.create_index(
        "ix_inv_item_ordem",
        "inventario_item",
        ["ordem_contagem"],
    )

    op.create_index(
        "ix_inv_item_status",
        "inventario_item",
        ["status"],
    )

    op.create_index(
        "ix_inv_item_sku",
        "inventario_item",
        ["produto_sku"],
    )

    op.create_index(
        "ix_inv_item_localizacao",
        "inventario_item",
        ["localizacao_codigo"],
    )

    op.create_index(
        "ix_inv_item_produto_localizacao",
        "inventario_item",
        ["produto_localizacao_id"],
    )


def downgrade() -> None:

    op.drop_index(
        "ix_inv_item_produto_localizacao",
        table_name="inventario_item",
    )

    op.drop_index(
        "ix_inv_item_localizacao",
        table_name="inventario_item",
    )

    op.drop_index(
        "ix_inv_item_sku",
        table_name="inventario_item",
    )

    op.drop_index(
        "ix_inv_item_status",
        table_name="inventario_item",
    )

    op.drop_index(
        "ix_inv_item_ordem",
        table_name="inventario_item",
    )

    op.drop_index(
        "ix_inv_item_inventario",
        table_name="inventario_item",
    )

    op.drop_table("inventario_item")