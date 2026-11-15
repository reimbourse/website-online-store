from datetime import UTC, datetime, timedelta

from app.core.config import settings
from app.core.security import (
    create_access_token,
    create_refresh_token,
    hash_password,
    verify_password,
)
from app.models.user import User
from app.repositories.auth import RefreshTokenRepository, UserRepository
from app.schemas.user import UserLogin, UserRegister


class AuthError(Exception):
    pass


class InvalidCredentialsError(AuthError):
    pass


class EmailAlreadyExistsError(AuthError):
    pass


class AuthService:
    def __init__(self, user_repo: UserRepository, token_repo: RefreshTokenRepository):
        self.user_repo = user_repo
        self.token_repo = token_repo

    async def login_user(self, payload: UserLogin):
        user = await self.user_repo.get_by_email(payload.email)

        if not user or not verify_password(payload.password, user.password_hash):
            raise InvalidCredentialsError("Invalid credentials")

        access_token = create_access_token({"sub": str(user.id)})
        refresh_token = create_refresh_token({"sub": str(user.id)})
        expires_at = datetime.now(UTC) + timedelta(
            days=settings.REFRESH_TOKEN_EXPIRE_DAYS
        )

        await self.token_repo.create_refresh_token(
            token=refresh_token, user_id=user.id, expires_at=expires_at
        )

        return {
            "access_token": access_token,
            "token_type": "bearer",
            "refresh_token": refresh_token,
        }

    async def register_user(self, payload: UserRegister) -> User:
        if await self.user_repo.get_by_email(payload.email):
            raise EmailAlreadyExistsError("Email already registered")

        return await self.user_repo.create(
            email=payload.email,
            password_hash=hash_password(payload.password),
            first_name=payload.first_name,
            last_name=payload.last_name,
        )
