from fastapi import APIRouter, Depends

from src.api.google_auth_call.schemas import GoogleAuthURLResponse
from src.tools.google_auth_client.main import GoogleAuthClient

google_router = APIRouter(prefix="/auth/google", tags=["Google Auth"])


@google_router.get("/url", response_model=GoogleAuthURLResponse)
async def get_google_auth_url(
    chat_id: int,
    google_client: GoogleAuthClient = Depends(),
) -> GoogleAuthURLResponse:

    url = google_client.get_authorization_url(chat_id=chat_id)

    return GoogleAuthURLResponse(url=url)
