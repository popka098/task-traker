import os
from os.path import join, dirname
from turtle import dot
from dotenv import load_dotenv

from pydantic_settings import BaseSettings


dotenv_path = join(dirname(__file__), ".env")
load_dotenv(dotenv_path)
class Settings(BaseSettings):
    SECRET_KEY : str = os.environ.get("SECRET_KEY", "")
    ALGORITHM : str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES : int = 60

settings = Settings()