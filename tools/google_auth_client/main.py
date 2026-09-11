from google_auth_oauthlib.flow import Flow
from src.settings import settings

class GoogleAuthClient:
    def __init__(self) -> None:
        self._scopes = ["https://www.googleapis.com/auth/calendar.events"]
        self._redirect_uri = settings.GOOGLE_REDIRECT_URI

    def _build_flow(self) -> Flow:
        client_config = {
            "web": {
                "client_id": settings.GOOGLE_CLIENT_ID,
                "client_secret": settings.GOOGLE_CLIENT_SECRET,
                "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                "token_uri": "https://oauth2.googleapis.com/token",
            }
        }
        return Flow.from_client_config(
            client_config=client_config,
            scopes=self._scopes,
            redirect_uri=self._redirect_uri,
        )

    def get_authorization_url(self, chat_id: int) -> str:
        flow = self._build_flow()

        authorization_url, _ = flow.authorization_url(
            access_type="offline",
            prompt="consent",
            state=str(chat_id),
        )
        return authorization_url
