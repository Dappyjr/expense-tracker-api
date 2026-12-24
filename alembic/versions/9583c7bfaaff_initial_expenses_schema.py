"""initial expenses schema

Revision ID: 9583c7bfaaff
Revises: 
Create Date: 2026-12-24 07:55:21.506310

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '9583c7bfaaff'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "expenses",

        sa.Column(
            "id",
            sa.Integer(),
            autoincrement=True,
            nullable=False
        ),

        sa.Column(
            "title",
            sa.String(length=100),
            nullable=False
        ),

        sa.Column(
            "amount",
            sa.Numeric(precision=12, scale=2),
            nullable=False
        ),

        sa.Column(
            "created_at",
            sa.DateTime(),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False
        ),

        sa.PrimaryKeyConstraint("id")
    )


def downgrade() -> None:
    op.drop_table("expenses")
