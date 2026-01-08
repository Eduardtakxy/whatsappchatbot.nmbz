"""initial migration

Revision ID: 0001_initial
Revises: 
Create Date: 2025-12-23
"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = '0001_initial'
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    # Use SQLAlchemy metadata to create tables (convenience for scaffold)
    bind = op.get_bind()
    from models import Base as ModelsBase
    ModelsBase.metadata.create_all(bind=bind)


def downgrade():
    bind = op.get_bind()
    from models import Base as ModelsBase
    ModelsBase.metadata.drop_all(bind=bind)
