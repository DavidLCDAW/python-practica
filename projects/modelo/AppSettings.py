from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent


class AppSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    DB_CONNECTION: str = Field(
        "mongodb", description="Tipo de base de datos (e.g., postgresql, mysql)"
    )
    DB_HOST: str = Field("localhost", description="Host de la base de datos")
    DB_PORT: int = Field(27017, description="Puerto de la base de datos")
    DB_DATABASE: str = Field("ejemplo", description="Base de datos a la que conectarse")
    DB_USERNAME: str = Field("usuario", description="Usuario de la base de datos")
    DB_PASSWORD: str = Field("clave", description="Contraseña de la base de datos")
    HOST_PORT: int = Field(
        8000, description="Puerto donde correr la aplicación FastAPI"
    )
