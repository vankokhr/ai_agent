import datetime

from sqlalchemy import String, BigInteger, ForeignKey, func, DateTime
from sqlalchemy.orm import Mapped, mapped_column
from src.models.base import BaseModel


class Logs(BaseModel):
    __tablename__ = "logs"

    id: Mapped[int] = mapped_column(primary_key=True, comment="Log ID")
    request: Mapped[str] = mapped_column(String, comment="Log of Request")
    response: Mapped[str] = mapped_column(String, comment="Log of Response")
    create_time: Mapped[datetime.datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        comment="Log creation time",
    )
    chat_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("user.chat_id"), comment="Chat ID"
    )
