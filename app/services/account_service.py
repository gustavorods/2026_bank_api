from uuid import uuid4

from app.models.account import Account

from app.repositories.account_repository import (
    AccountRepository
)

class AccountService:

    @staticmethod
    def create_account(
        db,
        user_id
    ):

        account = Account(
            account_number=str(uuid4())[:10],
            agency="0001",
            balance=150,
            status="ACTIVE",
            user_id=user_id
        )

        return AccountRepository.create(
            db,
            account
        )