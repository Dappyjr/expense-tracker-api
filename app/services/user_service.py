from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.user import User
from app.schemas.user import UserCreate
from app.security.password import hash_password


def get_user_by_email(
    db: Session,
    email: str
):

    statement = select(User).where(
        User.email == email
    )

    return db.scalars(statement).first()


def create_user(
    db: Session,
    user: UserCreate
):

    normalized_email = str(user.email).lower()

    new_user = User(
        email=normalized_email,
        hashed_password=hash_password(user.password)
    )

    try:
        db.add(new_user)
        db.commit()
        db.refresh(new_user)

    except IntegrityError:
        db.rollback()
        return None

    except Exception:
        db.rollback()
        raise

    return new_user
