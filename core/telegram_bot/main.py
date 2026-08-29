from typing import Any
from aiogram import Bot, Dispatcher, Router, types


class TelegramWebhookService:
    def __init__(self, bot: Bot, dispatcher: Dispatcher) -> None:
        self._bot = bot
        self._dp = dispatcher

    async def process_update(self, payload: dict[str, Any]) -> None:
        update = types.Update(**payload)
        await self._dp.feed_update(self._bot, update)
