from aiogram.filters import CommandStart
from aiogram import Bot, Dispatcher, Router, types
from sqlalchemy.ext.asyncio import AsyncSession

from src.core.telegram_bot.middleware import DbSessionMiddleware
from src.repositories.user.user import UserRepository
from src.settings import settings

telegram_bot = Bot(token=settings.TELEGRAM_BOT_TOKEN)
telegram_dispatcher = Dispatcher()
telegram_router = Router()


@telegram_router.message(CommandStart())
async def start_handler(message: types.Message, session: AsyncSession) -> None:

    repo = UserRepository(session=session)

    await message.answer("got there")

    user = await repo.get_or_create_user(
        telegram_id=message.from_user.id,
        chat_id=message.chat.id,
        username=message.from_user.username,
        first_name=message.from_user.first_name,
        last_name=message.from_user.last_name,
    )

    await message.answer(f"Вітаю, {user.first_name or 'користувач'}!")


@telegram_router.message()
async def send_echo_back_to_user(message: types.Message) -> None:
    await message.answer("Another message!")


telegram_dispatcher.message.middleware(DbSessionMiddleware())
telegram_dispatcher.include_router(telegram_router)
