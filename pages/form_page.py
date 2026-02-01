from __future__ import annotations

import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class FormPage(BasePage):
    """Page object for the automation practice form."""

    PATH = "/automation-practice-form"

    def open(self) -> None:
        super().open(self.PATH)
        self.remove_fixed_banners()

    def fill_form(
        self,
        first_name: str,
        last_name: str,
        email: str,
        gender_value: str,
        mobile: str,
    ) -> None:
        """Fill in the main fields of the registration form."""
        with allure.step("Populate the registration form fields"):
            self.wait.until(
                EC.visibility_of_element_located((By.ID, "firstName"))
            ).send_keys(first_name)
            self.driver.find_element(By.ID, "lastName").send_keys(last_name)
            self.driver.find_element(By.ID, "userEmail").send_keys(email)
            self.driver.find_element(
                By.XPATH, f"//label[normalize-space()='{gender_value}']"
            ).click()
            self.driver.find_element(By.ID, "userNumber").send_keys(mobile)

    def submit(self) -> None:
        """Submit the form."""
        with allure.step("Submit the practice form"):
            self.driver.find_element(By.ID, "submit").click()

    def modal_is_visible(self) -> bool:
        """Check that the confirmation modal is displayed."""
        with allure.step("Ensure the confirmation modal appears"):
            modal = self.wait.until(
                EC.visibility_of_element_located((By.CLASS_NAME, "modal-content"))
            )
            return modal.is_displayed()

