from typing import Any, AsyncGenerator

from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
)
from sqlalchemy.orm import (
    DeclarativeBase,
)

from .db_config import (
    POSTGRES_DB,
    POSTGRES_HOST,
    POSTGRES_PASSWORD,
    POSTGRES_PORT,
    POSTGRES_USER,
)


def get_db_url() -> str:
    return (
        f"postgresql+asyncpg://{POSTGRES_USER}"
        f":{POSTGRES_PASSWORD}"
        f"@{POSTGRES_HOST}:{POSTGRES_PORT}"
        f"/{POSTGRES_DB}"
    )


class Base(DeclarativeBase):
    pass


async def get_session(
    sessionmaker: async_sessionmaker[Any],
) -> AsyncGenerator[AsyncSession, None]:
    async with sessionmaker() as session:
        yield session
