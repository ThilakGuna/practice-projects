"""changed time to datetime

Revision ID: 24f4c4977698
Revises: f594bb18b32e
Create Date: 2025-11-07 11:39:11.550940

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision: str = '24f4c4977698'
down_revision: Union[str, Sequence[str], None] = 'f594bb18b32e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    # Convert time → datetime by adding today's date
    op.alter_column(
        'bookings',
        'start_time',
        type_=sa.DateTime(),
        postgresql_using="(CURRENT_DATE + start_time)"
    )

    op.alter_column(
        'bookings',
        'end_time',
        type_=sa.DateTime(),
        postgresql_using="(CURRENT_DATE + end_time)"
    )


def downgrade():
    # Convert datetime → time by extracting only time part
    op.alter_column(
        'bookings',
        'start_time',
        type_=sa.Time(),
        postgresql_using="start_time::time"
    )

    op.alter_column(
        'bookings',
        'end_time',
        type_=sa.Time(),
        postgresql_using="end_time::time"
    )