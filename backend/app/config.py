import os

from dotenv import load_dotenv

# Read .env if present; real environment variables (docker-compose, server) take priority.
load_dotenv()


class Config:
    SQLALCHEMY_DATABASE_URI = os.environ['DATABASE_URL']
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = os.environ['SECRET_KEY']
    JWT_SECRET_KEY = os.environ['JWT_SECRET_KEY']
    GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY')
    REDIS_URL = os.environ.get('REDIS_URL', 'redis://redis:6379/0')
    AGORA_APP_ID = os.environ.get('AGORA_APP_ID')
    AGORA_APP_CERTIFICATE = os.environ.get('AGORA_APP_CERTIFICATE')
