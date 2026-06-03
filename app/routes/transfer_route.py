from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.security.dependencies import get_current_user

from app.repositories.account_repository import AccountRepository
from app.schemas.transfer_schema import TransferRequest
from app.services.transfer_service import TransferService

router = APIRouter(
    prefix="/transfer",
    tags=["Transfer"]
)


@router.post("/")
def transfer(
    data: TransferRequest,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    from_account = AccountRepository.find_by_user_id(
        db,
        user.id
    )

    transaction = TransferService.transfer(
        db,
        from_account,
        data.to_account_number,
        data.amount
    )

    return {
        "transaction_id": transaction.id,
        "status": transaction.status,
        "amount": float(transaction.amount)
    }