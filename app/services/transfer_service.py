from decimal import Decimal

from app.models.transaction import Transaction


class TransferService:

    @staticmethod
    def transfer(
        db,
        from_account,
        to_account_number,
        amount
    ):

        try:
            to_account = db.query(from_account.__class__).filter(
                from_account.__class__.account_number == to_account_number
            ).first()

            if not to_account:
                raise Exception("Destination account not found")

            amount = Decimal(str(amount))

            if from_account.balance < amount:
                raise Exception("Insufficient balance")

            # movimentação de saldo
            from_account.balance -= amount
            to_account.balance += amount

            db.add(from_account)
            db.add(to_account)

            # transação saída
            transaction_out = Transaction(
                from_account_id=from_account.id,
                to_account_id=to_account.id,
                amount=amount,
                transaction_type="TRANSFER_OUT",
                status="SUCCESS"
            )

            # transação entrada
            transaction_in = Transaction(
                from_account_id=from_account.id,
                to_account_id=to_account.id,
                amount=amount,
                transaction_type="TRANSFER_IN",
                status="SUCCESS"
            )

            db.add(transaction_out)
            db.add(transaction_in)

            # commit único 
            db.commit()

            # garantir IDs gerados
            db.refresh(transaction_out)
            db.refresh(transaction_in)

            return transaction_out

        except Exception as e:
            db.rollback()
            raise e