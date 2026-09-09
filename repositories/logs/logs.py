from typing import Sequence
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from src.models import User
from src.models.logs import Logs


class LogsRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def create_log(
        self,
        chat_id: int,
        request: str,
        response: str,
    ) -> Logs:

        log = Logs(
            chat_id=chat_id,
            request=request,
            response=response,
        )
        self._session.add(log)
        await self._session.commit()
        await self._session.refresh(log)
        return log

    async def get_logs_by_chat_id(
        self,
        chat_id: int,
        limit: int = 50,
        offset: int = 0,
    ) -> Sequence[Logs]:

        stmt = (
            select(Logs)
            .where(Logs.chat_id == chat_id)
            .order_by(Logs.create_time.desc())
            .limit(limit)
            .offset(offset)
        )
        result = await self._session.execute(stmt)
        return result.scalars().all()

    async def get_number_of_logs_for_user(self, chat_id: int) -> int:
        stmt = select(func.count(Logs.id)).where(Logs.chat_id == chat_id)
        result = await self._session.scalar(stmt)
        # stmt = select(func.count(Logs.id)).join(User, Logs.chat_id==Users.chat_id).where(User.id == user_id)

        # result = await self._session.scalar(stmt)
        return result
