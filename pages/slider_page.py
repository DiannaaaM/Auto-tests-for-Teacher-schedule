from __future__ import annotations

import allure
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class SliderPage(BasePage):
    """Page object for the slider component."""

    PATH = "/slider"

    def open(self) -> None:
        super().open(self.PATH)

    def set_slider_value(self, offset: int) -> None:
        """Move slider thumb by an offset to change the value."""
        with allure.step(f"Move slider thumb by {offset} pixels"):
            slider = self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "range-slider")))
            ActionChains(self.driver).click_and_hold(slider).move_by_offset(offset, 0).release().perform()

    def read_slider_value(self) -> str:
        """Return the badge that displays the slider value."""
        with allure.step("Read slider value indicator"):
            return self.driver.find_element(By.ID, "sliderValue").text

