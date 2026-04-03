from app.core.security import create_token, hash_password, verify_password
from app.exceptions.custom_exceptions import BadRequestException, InvalidCredentialsException
from app.utils.constants import ROLES
from app.utils.helpers import model_to_dict


class AuthService:
    def __init__(self, user_repo):
        self.user_repo = user_repo

    async def register_user(self, user_in):
        user_in.email = user_in.email.strip().lower()
        if user_in.role not in ROLES:
            raise BadRequestException("Invalid role")

        existing_user = await self.user_repo.get_user_by_email(user_in.email)
        if existing_user:
            raise BadRequestException("Email already registered")

        user_data = model_to_dict(user_in)
        user_data["password"] = hash_password(user_data["password"])
        user_data["is_active"] = True

        created_user = await self.user_repo.create_user(user_data)
        return {
            "message": "User registered successfully",
            "user": {
                "_id": created_user["_id"],
                "name": created_user["name"],
                "email": created_user["email"],
                "role": created_user["role"],
                "is_active": created_user["is_active"],
            },
        }

    async def authenticate_user(self, email: str, password: str):
        email = email.strip().lower()
        user = await self.user_repo.get_user_by_email(email)
        if not user or not verify_password(password, user["password"]):
            raise InvalidCredentialsException()

        if "$" not in user["password"]:
            await self.user_repo.update_password(user["_id"], hash_password(password))

        token = create_token({"sub": user["_id"], "role": user["role"]})
        return {
            "access_token": token,
            "token_type": "bearer",
            "role": user["role"],
            "user_id": user["_id"],
        }
