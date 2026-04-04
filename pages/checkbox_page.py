from __future__ import annotations

import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CheckboxPage(BasePage):
    """Page object for the checkbox tree component."""

    PATH = "/checkbox"

    def open(self) -> None:
        super().open(self.PATH)
        self.remove_fixed_banners()

    def toggle_checkbox(self, label_text: str) -> None:
        """Toggle a checkbox by its visible label."""
        with allure.step(f"Toggle '{label_text}' checkbox"):
            checkbox_element = self.wait.until(
                EC.element_to_be_clickable(
                    (
                        By.XPATH,
                        f"//span[@class='rct-title' and normalize-space(text())='{label_text}']",
                    )
                )
            )
            checkbox_element.click()

    def selected_checkboxes(self) -> list[str]:
        """Return the list of selected item labels."""
        with allure.step("Collect selected checkbox labels"):
            self.wait.until(
                EC.visibility_of_element_located((By.ID, "result"))
            )
            items = self.driver.find_elements(By.XPATH, "//span[@class='text-success']")
            return [item.text for item in items]

