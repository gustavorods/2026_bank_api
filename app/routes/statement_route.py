from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.security.dependencies import get_current_user
from app.repositories.account_repository import AccountRepository
from app.services.statement_service import StatementService

router = APIRouter(
    prefix="/statements",
    tags=["Statements"]
)


@router.get("/")
def get_statement(
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    account = AccountRepository.find_by_user_id(
        db,
        user.id
    )

    transactions = StatementService.get_statement(
        db,
        account.id
    )

    return [
        {
            "id": t.id,
            "type": t.transaction_type,
            "amount": float(t.amount),
            "created_at": t.created_at
        }
        for t in transactions
    ]