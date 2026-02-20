"""add role enum to customers

Revision ID: 544b4f9e7ef6
Revises: 24f4c4977698
Create Date: 2025-11-26 15:53:30.056484

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '544b4f9e7ef6'
down_revision: Union[str, Sequence[str], None] = '24f4c4977698'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    role_enum = sa.Enum('ADMIN', 'USER', name='role')
    role_enum.create(op.get_bind(), checkfirst=True)

    op.add_column(
        'customers',
        sa.Column('role', sa.Enum('ADMIN', 'USER', name='role'), nullable=True)
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('customers', 'role')

    role_enum = sa.Enum('ADMIN', 'USER', name='role')
    role_enum.drop(op.get_bind(), checkfirst=True)
