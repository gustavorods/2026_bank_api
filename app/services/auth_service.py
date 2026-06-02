from app.repositories.user_repository import UserRepository

from app.security.security import (
    verify_password,
    create_access_token
)

class AuthService:
    
    @staticmethod
    def login(
        db,
        email,
        password
    ):
        
        user = UserRepository.find_by_email(
            db,
            email
        )

        if not user:
            raise Exception(
                "Invalid Credentials"
            )
        
        valid = verify_password(
            password,
            user.password
        )

        if not valid:
            raise Exception(
                "Invalid Credentials"
            )
        
        token = create_access_token(
            {
                "sub": str(user.id)
            }
        )

        return token 