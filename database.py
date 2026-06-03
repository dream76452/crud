from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from config import settings
engine=create_async_engine(settings.DATABASE_URL,echo=True)
async_session=async_sessionmaker(bind=engine,class_=AsyncSession)
async def get_db():
    async with async_session() as session:
        yield session
