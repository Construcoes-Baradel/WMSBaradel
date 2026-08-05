"""build0015_status_maior

Revision ID: 6f98faf45f93
Revises: c69f345e4761
Create Date: 2026-08-05 09:12:00.458391

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '6f98faf45f93'
down_revision: Union[str, Sequence[str], None] = 'c69f345e4761'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.alter_column(
    "inventario_item",
    "status",
    type_=sa.String(length=30),
)


def downgrade() -> None:
    """Downgrade schema."""
    op.alter_column(
    "inventario_item",
    "status",
    type_=sa.String(length=20),
)
