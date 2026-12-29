from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.services.user_service import get_user_by_email
from app.security.password import verify_password
from app.security.jwt_handler import create_access_token

import logging

logger =logging.getLogger(__name__)
# This line tells Swagger UI where to send the login credentials
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):

    email = form_data.username.strip().lower()

    user = get_user_by_email(db, email)

    if user is None:

        logger.warning(
            "Login failed: User not found"
        )

        raise HTTPException(
            status_code=401,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"}
        )

    password_valid = verify_password(
        form_data.password,
        user.hashed_password
    )

    if not password_valid:

        logger.warning(
            "Login failed: Password verification failed"
        )

        raise HTTPException(
            status_code=401,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"}
        )

    access_token = create_access_token(user.id)

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }
