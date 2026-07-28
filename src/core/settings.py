from functools import lru_cache

from dotenv import find_dotenv, load_dotenv
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

env_path = find_dotenv()
if env_path:
    load_dotenv(env_path)


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )

    app_name: str = Field(default="", alias="APP_NAME")
    app_env: str = Field(default="development", alias="APP_ENV")
    debug: bool = Field(default=False, alias="DEBUG")

    database_server: str = Field(default="", alias="DATABASE_SERVER")
    database_name: str = Field(default="", alias="DATABASE_NAME")
    database_username: str = Field(default="", alias="DATABASE_USERNAME")
    database_password: str = Field(default="", alias="DATABASE_PASSWORD")
    database_port: int = Field(default=1433, alias="DATABASE_PORT")


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
