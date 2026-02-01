from dataclasses import dataclass
from pathlib import Path
from typing import Optional
import os

from dotenv import load_dotenv

env_file = Path(__file__).parent.parent / ".env"
if env_file.exists():
    load_dotenv(env_file)


@dataclass(frozen=True)
class Settings:
    """Application settings backed by environment variables."""

    base_ui_url: str = os.getenv("BASE_UI_URL", "https://demoqa.com")
    api_base_url: str = os.getenv("API_BASE_URL", "https://api-teachers.skyeng.ru/v2")
    api_auth_cookie: Optional[str] = os.getenv("API_AUTH_COOKIE")
    ui_auth_cookie: Optional[str] = os.getenv("UI_AUTH_COOKIE")
    api_timeout: int = int(os.getenv("API_TIMEOUT", "10"))
    chrome_headless: bool = os.getenv("CHROME_HEADLESS", "true").lower() == "true"


settings = Settings()

