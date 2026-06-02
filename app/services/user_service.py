from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.security.security import hash_password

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

        return UserRepository.create(
            db,
            user    
        )