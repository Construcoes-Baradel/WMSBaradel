"""BUILD0013.13 - ajuste_aplicado

Revision ID: ac18b16af970
Revises: COLOQUE_O_ID_GERADO
Create Date: 2026-08-03 14:15:10.010704

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ac18b16af970'
down_revision: Union[str, Sequence[str], None] = '6abf1e5b1fc7'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
