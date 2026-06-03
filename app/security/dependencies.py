from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer
from sqlalchemy.orm import Session

from app.database import get_db
from app.security.security import decode_access_token
from app.repositories.user_repository import UserRepository

bearer = HTTPBearer()

def get_current_user(
    token=Depends(bearer),
    db: Session = Depends(get_db)
):

    token_str = token.credentials

    payload = decode_access_token(token_str)

    user_id = payload.get("sub")

    user = UserRepository.find_by_id(
        db,
        user_id
    )

    if not user:
        raise HTTPException(
            status_code=401,
            detail="User not found"
        )

    return user