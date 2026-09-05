from aiogram.filters import CommandStart
from aiogram import Bot, Dispatcher, Router, types
from sqlalchemy.ext.asyncio import AsyncSession

from src.core.agent.factory import get_agent_service
from src.api.agent_call.endpoints import chat_endpoint, AgentServiceDep
from src.api.agent_call.schemas import AgentRequest
from src.core.telegram_bot.middleware import DbSessionMiddleware
from src.repositories.user.user import UserRepository
from src.settings import settings
from src.tools.weather_api_client.weather_data_client.dependency import get_solar_event_data_client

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
async def send_echo_back_to_user(
    message: types.Message, agent_service=AgentServiceDep
) -> None:

    if not message.text:
        await message.answer("Будь ласка, надішліть текстове повідомлення.")
        return

    await message.bot.send_chat_action(chat_id=message.chat.id, action="typing")

    result = await agent_service.run_agent(message=message.text)

    await message.answer(result)


telegram_dispatcher.message.middleware(DbSessionMiddleware())
telegram_dispatcher["agent_service"] = get_agent_service(solar_event_client=get_solar_event_data_client())
telegram_dispatcher.include_router(telegram_router)
