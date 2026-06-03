from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite+aiosqlite:///./item.db"
    DEBUG: bool = False
    SECRET_KEY:str="IESLgBKATEBoOncM7JUuAd1dlN9kSN70J-MgINV1Erw"
    ALGORITHM:str="HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES:int=30
    model_config = {"env_file": ".env", "extra": "ignore"}

settings = Settings()