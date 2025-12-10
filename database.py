from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from config import DATABASE_URL

engine = create_async_engine(DATABASE_URL, echo=True)  # Создаем асинхронный движок подключения к базе
AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False,
)  # Фабрика сессий для работы с БД

"""
Создание сессий регулируется асинхронной функцией-генератором, управление внутри за счет инсрукции with, отвечающей 
за полный цикл открытие/закрытие подключения
"""

async def get_session() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSessionLocal() as session:
        try:
            yield session  # Транзакция
        except Exception:
            await session.rollback()  # Откат транзакции
            raise  # Проброс ошибки
