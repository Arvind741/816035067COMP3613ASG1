from App.models import User
from App.database import db

def create_user(username, password, role="staff"):
    """Create and persist a new user. Returns the User instance."""
    newuser = User(username=username, password=password, role=role)
    db.session.add(newuser)
    db.session.commit()
    return newuser

def get_user_by_username(username):
    result = db.session.execute(db.select(User).filter_by(username=username))
    return result.scalar_one_or_none()

def get_user(id):
    return db.session.get(User, id)

def get_all_users():
    return db.session.scalars(db.select(User)).all()

def get_all_users_json():
    users = get_all_users()
    if not users:
        return []
    return [user.get_json() for user in users]

def update_user(id, username=None, role=None):
    user = get_user(id)
    if not user:
        return None
    if username:
        user.username = username
    if role:
        user.role = role
    db.session.commit()
    return user
