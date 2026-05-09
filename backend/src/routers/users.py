from typing import Annotated

import jwt
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.src.auth import hash_password, create_access_token, create_refresh_token, verify_password
from backend.src.db.models.user import User
from backend.src.db.database import get_db

from backend.src.schemas.users import (RefreshTokenRequest, UserRegister,
                                       UserLogin)

from backend.config import config


router = APIRouter(
    prefix="/users",
    tags=["Пользователи"]
)


@router.post(
    "/register",
    status_code=status.HTTP_201_CREATED
)
async def register(
        user: UserRegister,
        db: Annotated[AsyncSession, Depends(get_db)]
) -> dict:
    username_stmt = await db.scalars(
        select(User)
        .where(User.username == user.username)
    )
    username_user = username_stmt.first()

    if username_user:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,
                            detail="User already exists")

    new_user = User(
        username=user.username,
        hashed_password=hash_password(user.password)
    )
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)

    access_token = create_access_token(data={"sub": new_user.username, "id": new_user.id})
    refresh_token = create_refresh_token(data={"sub": new_user.username, "id": new_user.id})

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }


@router.post(
    "/login",
    status_code=status.HTTP_200_OK
)
async def login(
        form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
        db: Annotated[AsyncSession, Depends(get_db)]
):
    username_stmt = await db.scalars(
        select(User)
        .where(User.username == form_data.username)
    )
    user_info = username_stmt.first()

    if not user_info:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                            detail="Login data incorrect")

    if not verify_password(form_data.password, user_info.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                            detail="Login data incorrect")

    access_token = create_access_token(data={"sub": user_info.username, "id": user_info.id})
    refresh_token = create_refresh_token(data={"sub": user_info.username, "id": user_info.id})

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }


@router.post("/refresh-token", response_model=RefreshTokenRequest)
async def refresh_token_update(
        body: RefreshTokenRequest,
        db: Annotated[AsyncSession, Depends(get_db)]
):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate refresh token",
        headers={"WWW-Authenticate": "Bearer"},
    )

    old_refresh_token = body.refresh_token

    try:
        payload = jwt.decode(old_refresh_token, config.auth.secret_key, algorithms=[config.auth.algorithm])
        username: str | None = payload.get("sub")
        token_type: str | None = payload.get("token_type")

        if username is None or token_type != "refresh":
            raise credentials_exception

    except jwt.ExpiredSignatureError:
        raise credentials_exception
    except jwt.PyJWTError:
        raise credentials_exception

    result = await db.scalars(
        select(User).where(
            User.username == username,
        )
    )
    user = result.first()
    if user is None:
        raise credentials_exception

    new_refresh_token = create_refresh_token(
        data={"sub": user.username, "id": user.id}
    )

    return {
        "refresh_token": new_refresh_token,
        "token_type": "bearer",
    }


@router.post("/access-token")
async def access_token_update(
        body: RefreshTokenRequest,
        db: Annotated[AsyncSession, Depends(get_db)]
) -> dict:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate refresh token",
        headers={"WWW-Authenticate": "Bearer"},
    )

    user_refresh_token = body.refresh_token

    try:
        payload = jwt.decode(user_refresh_token, config.auth.secret_key, algorithms=[config.auth.algorithm])

        username: str | None = payload.get("sub")
        token_type: str | None = payload.get("token_type")

        if username is None or token_type != "refresh":
            raise credentials_exception

    except jwt.ExpiredSignatureError:
        raise credentials_exception
    except jwt.PyJWTError:
        raise credentials_exception

    user_stmt = await db.scalars(
        select(User)
        .where(User.username == username,)
    )
    user = user_stmt.first()

    if not user:
        raise credentials_exception

    new_access_token = create_access_token(
        data={"sub": user.username, "id": user.id}
    )

    return {
        "access_token": new_access_token,
        "token_type": "bearer"
    }