"""BUILD0013.10 - ajuste aplicado

Revision ID: 6abf1e5b1fc7
Revises: 14b1ea6ec629
Create Date: 2026-08-03 13:41:06.245305

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision = "6abf1e5b1fc7"
down_revision = "14b1ea6ec629"
branch_labels = None
depends_on = None


def upgrade():

    op.add_column(
        "inventario_item",
        sa.Column(
            "ajuste_aplicado",
            sa.Boolean(),
            nullable=False,
            server_default=sa.false(),
        ),
    )


def downgrade():

    op.drop_column(
        "inventario_item",
        "ajuste_aplicado",
    )