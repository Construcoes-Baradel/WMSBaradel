from alembic import op
import sqlalchemy as sa


revision = "4ee4901abba3"
down_revision = "6f98faf45f93"
branch_labels = None
depends_on = None


def upgrade():

    op.add_column(
        "inventario_item",
        sa.Column(
            "usuario_aprovacao_id",
            sa.Integer(),
            nullable=True,
        ),
    )

    op.add_column(
        "inventario_item",
        sa.Column(
            "aprovado_em",
            sa.DateTime(),
            nullable=True,
        ),
    )

    op.create_foreign_key(
        "fk_inv_item_usuario_aprovacao",
        "inventario_item",
        "usuario",
        ["usuario_aprovacao_id"],
        ["id"],
    )


def downgrade():

    op.drop_constraint(
        "fk_inv_item_usuario_aprovacao",
        "inventario_item",
        type_="foreignkey",
    )

    op.drop_column(
        "inventario_item",
        "aprovado_em",
    )

    op.drop_column(
        "inventario_item",
        "usuario_aprovacao_id",
    )