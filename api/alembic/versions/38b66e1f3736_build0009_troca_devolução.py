"""BUILD0009 - Troca/Devolução

Revision ID: 38b66e1f3736
Revises: 4873cf2e6eb2
Create Date: 2026-08-06 11:38:11.577789

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "38b66e1f3736"
down_revision: Union[str, Sequence[str], None] = "4873cf2e6eb2"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:

    op.add_column(
        "troca_devolucao",
        sa.Column(
            "marca",
            sa.String(length=100),
            nullable=False,
        ),
    )


def downgrade() -> None:

    op.drop_column(
        "troca_devolucao",
        "marca",
    )