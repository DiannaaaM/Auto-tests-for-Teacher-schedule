from __future__ import annotations

import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class BookStorePage(BasePage):
    """Page object for the book store section on DemoQA."""

    PATH = "/books"

    def open(self) -> None:
        super().open(self.PATH)
        self.wait.until(
            EC.visibility_of_element_located((By.ID, "searchBox"))
        )

    def search_book(self, query: str) -> None:
        """Enter text into the book search box."""
        with allure.step(f"Search for book with query '{query}'"):
            search_box = self.driver.find_element(By.ID, "searchBox")
            search_box.clear()
            search_box.send_keys(query)

    def get_visible_books(self) -> list[str]:
        """Return titles of currently visible books."""
        with allure.step("Extract titles of the books currently displayed"):
            rows = self.wait.until(
                EC.presence_of_all_elements_located((By.XPATH, "//div[@class='rt-td'][1]"))
            )
            return [row.text for row in rows if row.text.strip()]

