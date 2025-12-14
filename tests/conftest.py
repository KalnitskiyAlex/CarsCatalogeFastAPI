import pytest
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from models import Base

TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"

# Создаём движок
engine = create_async_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)

# Создаём фабрику сессий
TestingSessionLocal = sessionmaker(bind=engine, class_=AsyncSession, expire_on_commit=False, )


# Функции для создания/удаления таблиц
async def _create_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def _drop_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


@pytest.fixture(scope="session")
async def setup_db():
    await _create_tables()
    yield
    await _drop_tables()


# Фикстура сессии для каждого теста
@pytest.fixture(scope="function")
async def session(setup_db):
    s = TestingSessionLocal()
    try:
        yield s
    finally:
        await s.rollback()  # откат любых незафиксированных изменений
        await s.close()