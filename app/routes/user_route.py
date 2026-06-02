from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.database import get_db

from app.schemas.user_schema import UserCreate
from app.services.user_service import UserService

router = APIRouter()

@router.post("/users")
def create_user(
    user: UserCreate,
    db: Session = Depends(get_db)
):
    
    create_user = UserService.create_user(
        db,
        user
    )

    return {
        "id", create_user.id,
        "name", create_user.name,
        "email", create_user.email
    }