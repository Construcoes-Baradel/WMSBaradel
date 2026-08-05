"""BUILD0015.1 - segunda contagem

Revision ID: 2af4d4bff0b1
Revises: ac18b16af970
Create Date: 2026-08-03 17:30:47.751702

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '2af4d4bff0b1'
down_revision: Union[str, Sequence[str], None] = 'ac18b16af970'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():

    op.add_column(
        "inventario_item",
        sa.Column(
            "contagem_valida",
            sa.String(length=20),
            nullable=True,
        ),
    )

    op.add_column(
        "inventario_item",
        sa.Column(
            "necessita_recontagem",
            sa.Boolean(),
            nullable=False,
            server_default=sa.false(),
        ),
    )

    op.add_column(
        "inventario_item",
        sa.Column(
            "recontagem_finalizada",
            sa.Boolean(),
            nullable=False,
            server_default=sa.false(),
        ),
    )


def downgrade():

    op.drop_column(
        "inventario_item",
        "recontagem_finalizada",
    )

    op.drop_column(
        "inventario_item",
        "necessita_recontagem",
    )

    op.drop_column(
        "inventario_item",
        "contagem_valida",
    )