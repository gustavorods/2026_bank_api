from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database import get_db

from app.schemas.auth_schema import LoginRequest

from app.services.auth_service import AuthService

from app.schemas.auth_schema import (
    ForgotPasswordRequest,
    ResetPasswordRequest
)

from app.services.password_reset_service import PasswordResetService

router = APIRouter(
    prefix="/auth",
    tags=["auth"]
)

@router.post("/login")
def login(
    request: LoginRequest,
    db: Session = Depends(get_db)
):
    try:
        token = AuthService.login(
            db,
            request.email,
            request.password
        )

        return {
            "access_token": token,
            "token_type": "bearer"
        }
    except Exception as e:
        raise HTTPException(
            status_code=401,
            detail=str(e)
        )
    
@router.post("/forgot-password")
def forgot_password(request: ForgotPasswordRequest, db: Session = Depends(get_db)):

    token = PasswordResetService.create_reset_token(
        db,
        request.email
    )

    return {
        "message": "If email exists, instructions were sent",
        "token": token  # somente em desenvolvimento, em produção isso seria enviado por email
    }

@router.post("/reset-password")
def reset_password(request: ResetPasswordRequest, db: Session = Depends(get_db)):

    result = PasswordResetService.reset_password(
        db,
        request.token,
        request.new_password
    )

    return {
        "message": result
    }