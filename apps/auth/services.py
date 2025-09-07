from ..extensions import db, bcrypt
from ..models import User


def create_user(email: str, password: str, name: str | None = None) -> User:
    hashed_pw = bcrypt.generate_password_hash(password).decode()
    user = User(email=email, password_hash=hashed_pw, name=name)
    db.session.add(user)
    db.session.commit()
    return user


def verify_user(email: str, password: str) -> User | None:
    user = User.query.filter_by(email=email).first()
    if user and bcrypt.check_password_hash(user.password_hash, password):
        return user
    return None
