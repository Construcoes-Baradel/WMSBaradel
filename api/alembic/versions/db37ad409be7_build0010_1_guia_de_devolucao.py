"""BUILD0010.1 - Guia de devolucao

Revision ID: db37ad409be7
Revises: b31873d9c875
Create Date: 2026-08-06 13:46:36.618470

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "db37ad409be7"
down_revision: Union[str, Sequence[str], None] = "b31873d9c875"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:

    op.create_table(
        "guia_devolucao",

        sa.Column(
            "id",
            sa.Integer(),
            primary_key=True,
            autoincrement=True,
        ),

        sa.Column(
            "numero",
            sa.String(6),
            nullable=True,
            unique=True,
        ),

        sa.Column(
            "fornecedor_id",
            sa.Integer(),
            sa.ForeignKey("fornecedor.id"),
            nullable=False,
        ),

        sa.Column(
            "status",
            sa.Enum(
                "PENDENTE",
                "ENVIADA",
                "FINALIZADA",
                "CANCELADA",
                name="statusguiadevolucao",
            ),
            nullable=False,
        ),

        sa.Column(
            "observacao",
            sa.String(255),
            nullable=True,
        ),

        sa.Column(
            "data_envio",
            sa.DateTime(),
            nullable=True,
        ),

        sa.Column(
            "nf_devolucao",
            sa.String(50),
            nullable=True,
        ),

        sa.Column(
            "protocolo",
            sa.String(100),
            nullable=True,
        ),

        sa.Column(
            "arquivo_pdf",
            sa.String(255),
            nullable=True,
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
    )

    op.create_index(
        "ix_guia_devolucao_fornecedor_id",
        "guia_devolucao",
        ["fornecedor_id"],
    )


def downgrade() -> None:

    op.drop_index(
        "ix_guia_devolucao_fornecedor_id",
        table_name="guia_devolucao",
    )

    op.drop_table("guia_devolucao")