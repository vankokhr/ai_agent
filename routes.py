from fastapi import APIRouter

from src.api.telegram_secret_call.endpoints import telegram_router
from src.api.agent_call import chat_router
from src.api.weather_data import weather_router

api_router = APIRouter(prefix="/api")
api_router.include_router(chat_router)
api_router.include_router(weather_router)
api_router.include_router(telegram_router)
