from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.repositories.account_repository import AccountRepository
from app.security.dependencies import get_current_user

router = APIRouter(
    prefix="/accounts",
    tags=["Accounts"]
)

@router.get("/me")
def get_my_account(
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    account = AccountRepository.find_by_user_id(
        db,
        user.id
    )

    return {
        "account_number": account.account_number,
        "agency": account.agency,
        "balance": float(account.balance),
        "status": account.status
    }