from app.repositories.statement_repository import StatementRepository


class StatementService:

    @staticmethod
    def get_statement(db, account_id):

        transactions = StatementRepository.get_by_account(
            db,
            account_id
        )

        return transactions