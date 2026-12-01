"""[fork] Join the fork's migrations with upstream's session-token migration.

Upstream's c4f7a1d9b802 (session token) and the fork's own chain
(d0f1a2b3c4e5 trip times, e1a2b3c4d5f6 maintenance notifications) both start
from a7c9e2f4b610, which left two heads. This revision only joins them, so a
database on either side upgrades to the same place. It changes no schema.
"""

revision = 'f2b4c6d8e0a1'
down_revision = ('c4f7a1d9b802', 'e1a2b3c4d5f6')
branch_labels = None
depends_on = None


def upgrade():
    """Nothing to change: this revision only joins the two branches."""


def downgrade():
    """Nothing to change: this revision only joins the two branches."""
