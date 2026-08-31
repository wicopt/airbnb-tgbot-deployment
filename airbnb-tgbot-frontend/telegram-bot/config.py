from dataclasses import dataclass
from dotenv import load_dotenv
import os

load_dotenv()

@dataclass
class Config:
    bot_token: str
    rabbitmq_url: str
    auth_service_url: str
    auth_service_key: str
    backend_url: str

def load_config() -> Config:
    return Config(
        bot_token=os.getenv("BOT_TOKEN"),
        rabbitmq_url=os.getenv("RABBITMQ_URL"),
        auth_service_url=os.getenv("AUTH_SERVICE_URL"),
        auth_service_key=os.getenv("AUTH_SERVICE_KEY"),
        backend_url=os.getenv("BACKEND_URL"),
    )

settings = load_config()