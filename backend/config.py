from typing import Annotated
from pydantic_settings import BaseSettings
from pydantic import Field, ConfigDict


class BaseConfig(BaseSettings):
    model_config = ConfigDict(
        env_file="backend/.env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


class DatabaseSettings(BaseConfig):
    db_name: Annotated[str, Field(..., alias="DB_NAME")]
    db_host: Annotated[str, Field(..., alias="DB_HOST")]
    db_user: Annotated[str, Field(..., alias="DB_USER")]
    db_password: Annotated[str, Field(..., alias="DB_PASSWORD")]
    db_port: Annotated[int, Field(..., alias="DB_PORT")]

    @property
    def sqlalchemy_url(self) -> str:
        return f"postgresql+asyncpg://{self.db_user}:{self.db_password}@{self.db_host}:{self.db_port}/{self.db_name}"


class AuthSettings(BaseConfig):
    secret_key: Annotated[str, Field(..., alias="SECRET_KEY")]
    algorithm: Annotated[str, Field(..., alias="ALGORITHM")]
    access_token_expire_minutes: Annotated[int, Field(..., alias="ACCESS_TOKEN_EXPIRE_MINUTES")]
    refresh_token_expire_days: Annotated[int, Field(..., alias="REFRESH_TOKEN_EXPIRE_DAYS")]


class RedisSettings(BaseConfig):
    redis_url: Annotated[str, Field(..., alias="REDIS_URL")]


class Config(BaseSettings):
    db: DatabaseSettings = DatabaseSettings()
    auth: AuthSettings = AuthSettings()
    redis: RedisSettings = RedisSettings()


config = Config()