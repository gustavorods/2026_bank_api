from app.models.transaction import Transaction

class StatementRepository:

    @staticmethod
    def get_by_account(db, account_id):

        return db.query(Transaction).filter(
            (Transaction.from_account_id == account_id) |
            (Transaction.to_account_id == account_id)
        ).order_by(
            Transaction.created_at.desc()
        ).all()