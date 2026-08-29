from typing import Callable, Dict, Any, Awaitable
from aiogram import BaseMiddleware
from aiogram.types import TelegramObject

from src.settings.db import get_session


class DbSessionMiddleware(BaseMiddleware):

    async def __call__(
        self,
        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: Dict[str, Any],
    ) -> Any:
        async for session in get_session():
            data["session"] = session
            return await handler(event, data)


# TODO ітератори та генератори
# todo middleware vs in endpoint db session
# todo налаштувати тестування черзе постмен(знайти хедери для телеграму)
