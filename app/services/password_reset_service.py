from uuid import uuid4
from datetime import datetime, timedelta

from app.repositories.user_repository import UserRepository
from app.repositories.password_reset_repository import PasswordResetRepository
from app.security.security import hash_password
from app.models.password_reset import PasswordReset


class PasswordResetService:

    @staticmethod
    def create_reset_token(db, email):

        user = UserRepository.find_by_email(db, email)

        if not user:
            # por segurança não expõe se existe ou não
            return "If email exists, token was sent"

        token = str(uuid4())

        reset = PasswordReset(
            user_id=user.id,
            token=token,
            expires_at=datetime.utcnow() + timedelta(minutes=30)
        )

        PasswordResetRepository.create(db, reset)

        # aqui o certo mesmo seria enviar um email
        return token


    @staticmethod
    def reset_password(db, token, new_password):

        reset = PasswordResetRepository.find_by_token(db, token)

        if not reset:
            raise Exception("Invalid token")

        if reset.expires_at < datetime.utcnow():
            raise Exception("Token expired")

        user = UserRepository.find_by_id(db, reset.user_id)

        user.password = hash_password(new_password)

        db.commit()

        return "Password updated successfully"