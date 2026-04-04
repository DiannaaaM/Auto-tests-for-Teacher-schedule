from __future__ import annotations

from pathlib import Path
from typing import Dict, Any
from urllib.parse import urlparse

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

from config.settings import settings
from helpers.api_client import ApiClient
from helpers.cookies import parse_cookie_string
from helpers.data_loader import load_json


@pytest.fixture(scope="session")
def chrome_options() -> Options:
    options = Options()
    if settings.chrome_headless:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--no-sandbox")
    return options


@pytest.fixture
def browser(chrome_options: Options) -> webdriver.Chrome:
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
    driver.implicitly_wait(5)
    if settings.ui_auth_cookie:
        driver.get(settings.base_ui_url)
        domain = urlparse(settings.base_ui_url).hostname
        if domain:
            for cookie in parse_cookie_string(settings.ui_auth_cookie):
                cookie["domain"] = domain
                driver.add_cookie(cookie)
            driver.refresh()
    yield driver
    driver.quit()


@pytest.fixture(scope="session")
def api_client() -> ApiClient:
    if not settings.api_auth_cookie:
        pytest.skip("Set API_AUTH_COOKIE in .env to execute API tests")
    return ApiClient()


@pytest.fixture(scope="session")
def event_payloads() -> Dict[str, Dict[str, Any]]:
    payload_file = Path(__file__).parent / "test_data" / "events.json"
    return load_json(payload_file)


@pytest.fixture(scope="session")
def ui_test_data() -> Dict[str, Any]:
    data_file = Path(__file__).parent / "test_data" / "ui_data.json"
    return load_json(data_file)

