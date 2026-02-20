"""changed hashed password limit

Revision ID: 6eae4180026e
Revises: 53204e259d40
Create Date: 2025-10-24 11:37:05.328017

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '6eae4180026e'
down_revision: Union[str, Sequence[str], None] = '53204e259d40'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
        op.alter_column(
        'customers',
        'hashed_password',
        type_=sa.Text(),  # Text has no length limit
        existing_type=sa.String(length=20),
        existing_nullable=False
    )


def downgrade() -> None:
        op.alter_column(
        'customers',
        'hashed_password',
        type_=sa.String(length=20),
        existing_type=sa.Text(),
        existing_nullable=False
    )
