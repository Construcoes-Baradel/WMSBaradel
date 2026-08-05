"""BUILD0015.1 - segunda contagem

Revision ID: c69f345e4761
Revises: 2af4d4bff0b1
Create Date: 2026-08-03 17:31:14.402305

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'c69f345e4761'
down_revision: Union[str, Sequence[str], None] = '2af4d4bff0b1'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
