"""add story progress columns

Revision ID: c3f8a1d9b2e4
Revises: ba0c1ab9ee10
Create Date: 2026-09-12 00:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = 'c3f8a1d9b2e4'
down_revision: Union[str, Sequence[str], None] = 'ba0c1ab9ee10'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('stories', sa.Column('current_level', sa.Integer(), server_default='1', nullable=False))
    op.add_column('stories', sa.Column('total_experience', sa.Integer(), server_default='0', nullable=False))
    op.add_column('stories', sa.Column('completed_quest_count', sa.Integer(), server_default='0', nullable=False))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('stories', 'completed_quest_count')
    op.drop_column('stories', 'total_experience')
    op.drop_column('stories', 'current_level')
