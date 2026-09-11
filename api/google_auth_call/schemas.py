from pydantic import BaseModel


class GoogleAuthURLResponse(BaseModel):
    url: str
