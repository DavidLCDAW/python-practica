import os
from pathlib import Path
from typing import Any, Mapping

from pymongo import AsyncMongoClient
from pymongo.asynchronous.database import AsyncDatabase

from modelo.AppSettings import AppSettings


async def get_db() -> AsyncDatabase[Mapping[str, Any] | Any]:

    settings = AppSettings()

    try:
        uri: str = (
            f"mongodb://{settings.DB_USERNAME}:{settings.DB_PASSWORD}"
            f"@{settings.DB_HOST}:{settings.DB_PORT}/"
        )
        cliente = AsyncMongoClient(uri)
        return cliente[settings.DB_DATABASE]
    except Exception as e:
        raise Exception("The following error occurred: ", e)


async def close_db(db: AsyncDatabase[Mapping[str, Any] | Any]) -> None:
    await db.client.close()
