"""[fork] Join the fork's migrations with upstream's single sign-on migration.

Upstream's d5e6f7a8b9c1 (OIDC sub on users) and the fork's own chain
(f2b4c6d8e0a1) both end the history, so Alembic would see two heads. This
empty revision joins them; it changes no tables.

Revision ID: a3c5e7f9b1d2
Revises: d5e6f7a8b9c1, f2b4c6d8e0a1
Create Date: 2026-12-17

"""

revision = 'a3c5e7f9b1d2'
down_revision = ('d5e6f7a8b9c1', 'f2b4c6d8e0a1')
branch_labels = None
depends_on = None


def upgrade():
    pass


def downgrade():
    pass
