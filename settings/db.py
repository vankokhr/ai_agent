from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from src.settings import settings

# 1. Engine створюється один раз при запуску програми
engine: AsyncEngine = create_async_engine(url=settings.DATABASE_URL, echo=True)

# 2. Фабрика сесій створюється один раз
session_maker = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)


# 3. Генератор сесій для Middleware або FastAPI
async def get_session() -> AsyncGenerator[AsyncSession, None]:
    # ✅ Обов'язково викликаємо session_maker() зі дужками!
    async with session_maker() as session:
        yield session
