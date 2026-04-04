from __future__ import annotations

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


class BasePage:
    """Common helpers shared by page objects."""

    def __init__(self, driver: WebDriver, base_url: str) -> None:
        self.driver = driver
        self.base_url = base_url.rstrip("/")
        self.wait = WebDriverWait(driver, 10)

    def open(self, path: str) -> None:
        url = f"{self.base_url}{path}"
        self.driver.get(url)
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))

    def remove_fixed_banners(self) -> None:
        self.driver.execute_script(
            "document.querySelectorAll('[id=\"fixedban\"]').forEach(node => node.remove());"
        )

