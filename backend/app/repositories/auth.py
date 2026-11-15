import uuid
from datetime import datetime

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.token import RefreshToken
from app.models.user import User


class UserRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_email(self, email: str) -> User | None:
        result = await self.db.execute(select(User).where(User.email == email))
        user = result.scalar_one_or_none()
        return user

    async def create(
        self, email: str, password_hash: str, first_name: str, last_name: str
    ) -> User:
        user = User(
            email=email,
            password_hash=password_hash,
            first_name=first_name,
            last_name=last_name,
        )

        self.db.add(user)
        await self.db.commit()
        await self.db.refresh(user)
        return user


class RefreshTokenRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_refresh_token(
        self, token: str, user_id: uuid.UUID, expires_at: datetime
    ) -> RefreshToken:
        db_refresh_token = RefreshToken(
            token=token, user_id=user_id, expires_at=expires_at
        )

        self.db.add(db_refresh_token)
        await self.db.commit()
        return db_refresh_token
