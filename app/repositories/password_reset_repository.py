from app.models.password_reset import PasswordReset


class PasswordResetRepository:

    @staticmethod
    def create(db, reset):
        db.add(reset)
        db.commit()
        db.refresh(reset)
        return reset

    @staticmethod
    def find_by_token(db, token):
        return db.query(PasswordReset).filter(
            PasswordReset.token == token
        ).first()