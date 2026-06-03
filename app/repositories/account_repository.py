from app.models.account import Account

class AccountRepository:

    @staticmethod
    def create(
        db,
        account
    ):
        db.add(account)
        db.commit()
        db.refresh(account)

        return account

    @staticmethod
    def find_by_user_id(
        db,
        user_id
    ):
        return db.query(Account).filter(
            Account.user_id == user_id
        ).first()
    
    @staticmethod
    def update(db, account):
        db.commit()
        db.refresh(account)
        return account