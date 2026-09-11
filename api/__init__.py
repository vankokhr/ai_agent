from src.api.weather_data import weather_router
from src.api.agent_call import chat_router
from src.api.telegram_secret_call import telegram_router
from src.api.google_auth_call import google_router

all_routers = (
    chat_router,
    weather_router,
    telegram_router,
    google_router,
)
