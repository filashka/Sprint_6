# Sprint_6 — UI-автотесты для сервиса «Яндекс.Самокат»

## Описание проекта

Проект содержит UI-автотесты для учебного сервиса [«Яндекс.Самокат»](https://qa-scooter.education-services.ru/).
Тесты написаны на Python с использованием Selenium WebDriver, pytest и Page Object Model.
Allure используется для генерации отчётов.

## Покрытая функциональность

- **FAQ** — проверка выпадающего списка в разделе «Вопросы о важном» (8 вопросов)
- **Заказ самоката** — позитивный сценарий заказа через две точки входа (верхняя и нижняя кнопка «Заказать»), два набора данных
- **Навигация по логотипам** — клик по логотипу «Самокат» (главная), клик по логотипу «Яндекс» (Дзен)

## Требования

- Python 3.8+
- Mozilla Firefox
- GeckoDriver (совместимый с версией Firefox)
- Allure (для генерации HTML-отчёта)

## Установка зависимостей

```bash
pip install -r requirements.txt
```

## Запуск тестов

```bash
pytest tests/ -v --alluredir=allure_results
```

## Генерация Allure-отчёта

```bash
allure generate allure_results -o allure_report --clean
allure open allure_report
```

## Принципы написания тестов

- Page Object Model — локаторы и методы страниц вынесены в отдельные классы
- Используются только явные ожидания (WebDriverWait + expected_conditions)
- Параметризация (pytest.mark.parametrize) для FAQ и наборов данных заказа
- Allure-шаги (@allure.step) для читаемых отчётов
