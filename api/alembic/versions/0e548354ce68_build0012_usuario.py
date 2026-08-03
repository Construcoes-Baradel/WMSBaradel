"""build0012_usuario

Revision ID: 0e548354ce68
Revises: 8e9be89a92fd
Create Date: 2026-07-31 11:46:31.504649

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0e548354ce68'
down_revision: Union[str, Sequence[str], None] = '8e9be89a92fd'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():

    op.create_table(
        "usuario",

        sa.Column(
            "id",
            sa.Integer(),
            primary_key=True,
            autoincrement=True,
            nullable=False,
        ),

        sa.Column(
            "nome",
            sa.String(length=150),
            nullable=False,
        ),

        sa.Column(
            "login",
            sa.String(length=100),
            nullable=False,
        ),

        sa.Column(
            "senha_hash",
            sa.String(length=255),
            nullable=False,
        ),

        sa.Column(
            "ativo",
            sa.Boolean(),
            nullable=False,
            server_default=sa.true(),
        ),

        sa.Column(
            "administrador",
            sa.Boolean(),
            nullable=False,
            server_default=sa.false(),
        ),

        sa.Column(
            "criado_em",
            sa.DateTime(),
            server_default=sa.func.now(),
            nullable=False,
        ),

        sa.Column(
            "atualizado_em",
            sa.DateTime(),
            server_default=sa.func.now(),
            nullable=False,
        ),

        sa.UniqueConstraint("login"),
    )

    op.create_index(
        "ix_usuario_login",
        "usuario",
        ["login"],
        unique=True,
    )


def downgrade():

    op.drop_index(
        "ix_usuario_login",
        table_name="usuario",
    )

    op.drop_table("usuario")