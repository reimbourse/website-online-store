from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.models.user import User
from app.repositories.auth import RefreshTokenRepository, UserRepository
from app.schemas.token import Token
from app.schemas.user import UserLogin, UserRegister, UserResponse
from app.services.auth import AuthService

router = APIRouter(prefix="/auth", tags=["Auth"])


def get_auth_service(db: AsyncSession = Depends(get_db)) -> AuthService:
    user_repo = UserRepository(db)
    token_repo = RefreshTokenRepository(db)
    return AuthService(user_repo=user_repo, token_repo=token_repo)


@router.post(
    "/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED
)
async def register(
    payload: UserRegister, auth_service: AuthService = Depends(get_auth_service)
):
    user = await auth_service.register_user(payload=payload)
    return user


@router.post("/login", response_model=Token)
async def login(
    payload: UserLogin, auth_service: AuthService = Depends(get_auth_service)
):
    token_data = await auth_service.login_user(payload=payload)
    return token_data


@router.get("/me", response_model=UserResponse)
async def get_me(current_user: User = Depends(get_current_user)):
    return current_user
