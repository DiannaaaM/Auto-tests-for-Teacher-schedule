"""API tests inspired by the final manual checklist collection."""

from __future__ import annotations

from typing import Dict, Any

import allure
import pytest

from helpers.api_client import ApiClient


@pytest.mark.api
@allure.story("Создание события через API")
@allure.title("Пользователь может создать личное событие")
def test_create_personal_event(api_client: ApiClient, event_payloads: Dict[str, Any]) -> None:
    """Ensure POST /schedule/createPersonal returns 200 and payload contains identifiers."""
    payload = event_payloads["personal_event"]
    with allure.step("Создать личное событие через API"):
        response = api_client.create_personal_event(payload)
    assert response.status_code == 200
    data = response.json().get("data", {})
    payload_data = data.get("payload", {})
    event_id = payload_data.get("id")
    start_at = data.get("startAt")
    assert event_id, "ID must be returned after creation"
    with allure.step("Удалить созданное событие для очистки"):
        api_client.remove_personal_event({"id": event_id, "startAt": start_at})


@pytest.mark.api
@allure.story("Обновление события через API")
@allure.title("Пользователь может обновить ранее созданное личное событие")
def test_update_personal_event(api_client: ApiClient, event_payloads: Dict[str, Any]) -> None:
    """Create an event, update it, and verify startAt was adjusted."""
    with allure.step("Создать событие для обновления"):
        create_response = api_client.create_personal_event(event_payloads["personal_event"])
    assert create_response.status_code == 200
    create_data = create_response.json()["data"]
    event_id = create_data["payload"]["id"]
    current_start = create_data["startAt"]
    update_payload = {
        **event_payloads["personal_event_update"],
        "id": event_id,
        "oldStartAt": current_start,
        "startAt": event_payloads["personal_event_update"]["startAt"],
    }
    with allure.step("Обновить созданное событие"):
        update_response = api_client.update_personal_event(update_payload)
    assert update_response.status_code == 200
    assert (
        update_response.json()["data"]["startAt"]
        == event_payloads["personal_event_update"]["startAt"]
    )
    with allure.step("Убрать событие после проверки"):
        api_client.remove_personal_event({"id": event_id, "startAt": update_payload["startAt"]})


@pytest.mark.api
@allure.story("Просмотр событий через API")
@allure.title("Список событий возвращает актуальные записи")
def test_list_events_returns_data(api_client: ApiClient, event_payloads: Dict[str, Any]) -> None:
    """POST /schedule/events should return a payload with an events array."""
    with allure.step("Запросить события по заданному интервалу"):
        response = api_client.list_events(event_payloads["event_window"])
    assert response.status_code == 200
    payload = response.json().get("data", {})
    assert isinstance(payload.get("events"), list)


@pytest.mark.api
@allure.story("Удаление события через API")
@allure.title("Пользователь может удалить личное событие")
def test_remove_personal_event(api_client: ApiClient, event_payloads: Dict[str, Any]) -> None:
    """Create an event and then delete it to confirm the endpoint responds."""
    with allure.step("Создать событие перед удалением"):
        create_response = api_client.create_personal_event(event_payloads["personal_event"])
    assert create_response.status_code == 200
    create_data = create_response.json()["data"]
    event_id = create_data["payload"]["id"]
    start_at = create_data["startAt"]
    with allure.step("Удалить ранее созданное событие"):
        delete_response = api_client.remove_personal_event({"id": event_id, "startAt": start_at})
    assert delete_response.status_code == 200


@pytest.mark.api
@allure.story("Негативные сценарии API")
@allure.title("Создание события без названия возвращает ошибку")
def test_create_event_without_title(api_client: ApiClient, event_payloads: Dict[str, Any]) -> None:
    """The API should not accept payloads without a title."""
    with allure.step("Отправить запрос без названия события"):
        response = api_client.create_personal_event(event_payloads["invalid_event"])
    assert response.status_code != 200


@pytest.mark.api
@allure.story("Негативные сценарии API")
@allure.title("Удаление события без id возвращает ошибку")
def test_remove_event_without_id(api_client: ApiClient, event_payloads: Dict[str, Any]) -> None:
    """Attempting to delete without ID should return a bad request."""
    with allure.step("Отправить удаление без id"):
        response = api_client.remove_personal_event(event_payloads["delete_without_id"])
    assert response.status_code != 200

