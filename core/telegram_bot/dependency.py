from src.core.telegram_bot.handlers import telegram_bot, telegram_dispatcher
from src.core.telegram_bot.main import TelegramWebhookService


def get_telegram_webhook_service() -> TelegramWebhookService:
    return TelegramWebhookService(bot=telegram_bot, dispatcher=telegram_dispatcher)
