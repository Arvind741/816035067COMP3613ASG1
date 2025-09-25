from .user import *
from .shift import *
from .auth import login, setup_jwt, add_auth_context
from .auth import setup_jwt

from App.database import db
from App.models import User, Shift

def initialize():
    """
    Initialize DB (create_all) and create sample admin + staff if not present.
    Called by `flask init` CLI command.
    """
    db.create_all()
    # create default accounts if none exist
    if db.session.scalars(db.select(User)).first() is None:
        admin = User(username="admin", password="adminpass", role="admin")
        staff1 = User(username="alice", password="alicepass", role="staff")
        staff2 = User(username="bob", password="bobpass", role="staff")
        db.session.add_all([admin, staff1, staff2])
        db.session.commit()
    return "initialized"


# -----------------------------------------------------------------
# Stubs to satisfy imports from App.views and App.main (no JWT used)
# -----------------------------------------------------------------

def jwt_required(fn=None):
    """
    Dummy jwt_required decorator (no-op).
    Allows routes/views to import it without errors.
    """
    def wrapper(*args, **kwargs):
        return fn(*args, **kwargs) if fn else None
    return wrapper



