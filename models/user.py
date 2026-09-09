from sqlalchemy import String, Integer, BigInteger
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.models.base import BaseModel


class User(BaseModel):
    __tablename__ = "user"

    id: Mapped[int] = mapped_column(primary_key=True, comment="User ID")
    telegram_id: Mapped[int] = mapped_column(
        Integer, default=None, comment="Telegram ID"
    )
    chat_id: Mapped[int] = mapped_column(
        BigInteger, default=None, comment="Chat ID", unique=True
    )
    username: Mapped[str] = mapped_column(String(50), default=None, comment="Username")
    first_name: Mapped[str] = mapped_column(
        String(50), default=None, comment="First name"
    )
    last_name: Mapped[str] = mapped_column(
        String(50), default=None, comment="Last name"
    )
