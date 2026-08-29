from fastapi import Header, HTTPException, status

from src.settings import settings


def check_telegram_secret_token(
    secret_token: str | None = Header(alias="x-telegram-bot-api-secret-token"),
):
    if secret_token != settings.TELEGRAM_WEBHOOK_SECRET_TOKEN:

        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, detail="Invalid secret token"
        )
