from typing import AsyncGenerator

from sqlalchemy.ext.asyncio import AsyncSession

from ..connection import get_async_db


async def get_session() -> AsyncGenerator[AsyncSession, None]:
    async with get_async_db() as session:
        yield session
