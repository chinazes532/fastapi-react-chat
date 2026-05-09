from typing import Annotated
from pydantic import BaseModel, Field


class UserRegister(BaseModel):
    username: Annotated[str, Field(..., min_length=4, max_length=50, description="Никнейм пользователя")]
    password: Annotated[str, Field(..., min_length=8, description="Пароль пользователя")]


class UserLogin(BaseModel):
    username: Annotated[str, Field(..., min_length=4, max_length=50, description="Никнейм пользователя")]
    password: Annotated[str, Field(..., min_length=8, max_length=50, description="Пароль пользователя")]


class RefreshTokenRequest(BaseModel):
    refresh_token: Annotated[str, Field(..., description="Refresh-token пользователя")]