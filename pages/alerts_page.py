from __future__ import annotations

import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class AlertsPage(BasePage):
    """Page object that covers the alerts section."""

    PATH = "/alerts"

    def open(self) -> None:
        super().open(self.PATH)

    def wait_for_timer_alert(self, timeout: int = 7) -> str:
        """Trigger the timer alert and return its text."""
        with allure.step("Trigger timer alert and fetch text"):
            button = self.driver.find_element(By.ID, "timerAlertButton")
            button.click()
            wait = WebDriverWait(self.driver, timeout)
            alert = wait.until(EC.alert_is_present())
            alert_text = alert.text
            alert.accept()
            return alert_text

