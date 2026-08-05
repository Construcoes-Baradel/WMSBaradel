"""BUILD0013.7 - resultado inventario_item

Revision ID: 14b1ea6ec629
Revises: 683c1eaf7ff4
Create Date: 2026-08-03 12:08:04.900359

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "14b1ea6ec629"
down_revision: Union[str, Sequence[str], None] = "683c1eaf7ff4"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:

    op.add_column(
        "inventario_item",
        sa.Column(
            "resultado",
            sa.String(length=20),
            nullable=True,
        ),
    )


def downgrade() -> None:

    op.drop_column(
        "inventario_item",
        "resultado",
    )