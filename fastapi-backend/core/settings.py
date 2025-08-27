from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    SECRET_KEY : str = "1c23edcf593c80633d8cac782a0b852c7a47a5cd6ce75413209d97589302d65a"
    ALGORITHM : str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES : int = 60

settings = Settings()