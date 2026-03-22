from sqlalchemy import select
from database import async_session

class BaseDAO:
    model = None

    @classmethod
    async def find_all(cls, **filter_by):
        async with async_session() as session:
            query = select(cls.model).filter_by(**filter_by)
            users = await session.execute(query)
            return users.scalars().all()

    @classmethod
    async def find_one_or_none(cls, **filter_by):
        async with async_session() as session:
            query = select(cls.model).filter_by(**filter_by)
            users = await session.execute(query)
            return users.scalar_one_or_none()

    @classmethod
    async def find_one_or_none_by_id(cls, user_id: int):
        async with async_session() as session:
            query_user = select(cls.model).filter_by(user_id=user_id)
            result_users = await session.execute(query_user)
            return result_users.scalar_one_or_none()

