from typing import Any

from fastapi import APIRouter, Depends

from fastapi import HTTPException, Request, status

from src.core.telegram_bot.dependency import get_telegram_webhook_service
from src.core.telegram_bot.main import TelegramWebhookService
from src.api.telegram_secret_call.dependency import check_telegram_secret_token
from src.api.telegram_secret_call.schemas import WebhookResponse

telegram_router = APIRouter(prefix="/telegram", tags=["Telegram webhook"])


@telegram_router.post(
    "/webhook",
    response_model=WebhookResponse,
    status_code=status.HTTP_200_OK,
    dependencies=[Depends(check_telegram_secret_token)],
)
async def telegram_webhook(
    request: Request,
    webhook_service: TelegramWebhookService = Depends(get_telegram_webhook_service),
):
    # try:
    payload: dict[str, Any] = await request.json()
    print(payload)
    await webhook_service.process_update(payload)
    # except Exception:
    #     print(Exception)
    #     raise HTTPException(
    #         status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid JSON payload"
    #     )

    return WebhookResponse(status="ok")
