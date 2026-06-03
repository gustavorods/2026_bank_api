from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.security.security import hash_password
from app.services.account_service import (
    AccountService
)

class UserService:

    @staticmethod
    def create_user(db, data):

        user_exist = UserRepository.find_by_email(
            db, 
            data.email
        )

        if user_exist:
            raise Exception(
                "Email already exists"
            )
        
        user = User(
            name=data.name,
            email=data.email,
            password=hash_password(
                data.password
            )
        )

        created_user = UserRepository.create(
            db,
            user
        )

        AccountService.create_account(
            db,
            created_user.id
        )

        return created_user