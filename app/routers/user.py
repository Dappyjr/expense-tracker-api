from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from app.routers.auth import oauth2_scheme
from sqlalchemy.orm import Session

from app.database.connection import get_db

from app.schemas.user import (
    UserCreate,
    UserResponse
)

from app.services import user_service


router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.get("/me", dependencies=[Depends(oauth2_scheme)])
def get_current_user(token: str = Depends(oauth2_scheme)):
    '''Validate token'''
    pass


@router.post(
    "/register",
    status_code=201,
    response_model=UserResponse
)
def register_user(
    user: UserCreate,
    db: Session = Depends(get_db)
):

    existing_user = user_service.get_user_by_email(
        db,
        str(user.email).lower()
    )

    if existing_user:
        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )

    new_user = user_service.create_user(
        db,
        user
    )

    if new_user is None:
        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )

    return new_user
