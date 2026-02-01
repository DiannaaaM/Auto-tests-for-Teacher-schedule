# DW QA Automation

Проект реализует UI и API автотесты по чек-листу финальной работы по ручному тестированию с использованием `selenium`, `requests`, `pytest` и `allure`.

## Структура
- `config/` — конфигурация окружения и настроек.
- `pages/` — PageObject-объекты для UI-сценариев.
- `helpers/` — вспомогательные классы (API-клиент, загрузка данных).
- `test_data/` — json с шаблонами тестовых данных.
- `test/` — UI и API наборы (`test_ui.py`, `test_api.py`).

## Запуск автотестов
1. Создайте `.env` на основе `.env.example`, заполните `API_AUTH_COOKIE`, `UI_AUTH_COOKIE` и при необходимости `BASE_UI_URL`/`API_BASE_URL`.
2. Установите зависимости: `pip install -r requirements.txt`.
3. Запуск UI-тестов: `pytest -m "ui"`.
4. Запуск API-тестов: `pytest -m "api"`.
5. Запуск всех тестов: `pytest`.

Для генерации отчёта Allure используйте `allure serve` над каталогом `allure-results`.

## Финальный ручной проект
Ссылка: https://github.com/dianamurlaeva/DW_FinalManualTesting
