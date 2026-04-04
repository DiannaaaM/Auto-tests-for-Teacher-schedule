"""UI tests covering the final manual checklist interactions."""

from __future__ import annotations

import allure
import pytest

from config.settings import settings
from pages.alerts_page import AlertsPage
from pages.book_store_page import BookStorePage
from pages.checkbox_page import CheckboxPage
from pages.form_page import FormPage
from pages.slider_page import SliderPage


@pytest.mark.ui
@allure.story("Registration form")
@allure.title("Успешная отправка формы регистрации")
def test_registration_form(browser, ui_test_data) -> None:
    """Fill out the practice form and verify the confirmation modal."""
    form_data = ui_test_data["registration"]
    page = FormPage(browser, settings.base_ui_url)
    page.open()
    page.fill_form(
        first_name=form_data["first_name"],
        last_name=form_data["last_name"],
        email=form_data["email"],
        gender_value=form_data["gender"],
        mobile=form_data["mobile"],
    )
    page.submit()
    assert page.modal_is_visible()


@pytest.mark.ui
@allure.story("Book store search")
@allure.title("Поиск книги возвращает релевантные результаты")
def test_book_search_returns_relevant_results(browser, ui_test_data) -> None:
    """Verify the book store search filters entries."""
    book_data = ui_test_data["book_search"]
    page = BookStorePage(browser, settings.base_ui_url)
    page.open()
    page.search_book(book_data["query"])
    visible_titles = page.get_visible_books()
    with allure.step("Проверить наличие ожидаемого слова в результатах поиска"):
        assert any(
            book_data["expected_term"].lower() in title.lower() for title in visible_titles
        ), "Ожидаемый термин должен присутствовать в результатах"


@pytest.mark.ui
@allure.story("Checkbox tree")
@allure.title("Выбор чекбокса отражается в секции результатов")
def test_checkbox_selection_updates_result(browser) -> None:
    """Toggle a checkbox and ensure the result area lists it."""
    page = CheckboxPage(browser, settings.base_ui_url)
    page.open()
    page.toggle_checkbox("Home")
    selected = page.selected_checkboxes()
    with allure.step("Убедиться, что переключённый чекбокс отображается в результатах"):
        assert "Home" in selected


@pytest.mark.ui
@allure.story("Slider widget")
@allure.title("Слайдер изменяет значение при перетаскивании")
def test_slider_changes_value(browser) -> None:
    """Drag the slider and confirm the badge shows a new value."""
    slider_page = SliderPage(browser, settings.base_ui_url)
    slider_page.open()
    initial = slider_page.read_slider_value()
    slider_page.set_slider_value(30)
    updated = slider_page.read_slider_value()
    with allure.step("Сравнить значения слайдера до и после перетаскивания"):
        assert initial != updated, "Значение слайдера должно измениться"


@pytest.mark.ui
@allure.story("Alerts")
@allure.title("Временное алерт-сообщение появляется по таймеру")
def test_timer_alert_appears(browser) -> None:
    """Trigger the timer alert workflow."""
    alerts_page = AlertsPage(browser, settings.base_ui_url)
    alerts_page.open()
    alert_text = alerts_page.wait_for_timer_alert()
    with allure.step("Проверить текст всплывающего алерта"):
        assert "This alert appeared after 5 seconds" in alert_text

