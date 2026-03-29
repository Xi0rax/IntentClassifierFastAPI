# IntentClassifierFastAPI

[![Python Version](https://img.shields.io/badge/python-3.12.7-blue.svg)](https://www.python.org/downloads/release/python-3127/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

## Описание

**IntentClassifierFastAPI** — это веб-приложение, созданное с использованием FastAPI, которое предназначено для классификации намерений на основе входных данных. Приложение включает базовую аутентификацию и предоставляет RESTful API для обработки запросов на классификацию.

## Структура проекта

Проектная структура выглядит следующим образом:

```
IntentClassifierFastAPI/ 
├── app/ 
    ├── routes/ # Маршруты (endpoints) API  
    ├── schemas/ # Схемы данных 
    ├── utils/ # Утилиты и функции 
    ├── config.py # Файл конфигурации
    ├── main.py # Основной файл запуска приложения 
    └── ... # Дополнительные компоненты 
    ├── README.md # Этот файл 
    ├── requirements.txt # Зависимости проекта 
    └── External Libraries/ # Сторонние библиотеки
```

## Установка и запуск

1. **Клонируй репозиторий:**
   ```sh
   git clone https://github.com/yourusername/IntentClassifierFastAPI.git
   cd IntentClassifierFastAPI
   ```

2. **Создай виртуальное окружение и установите зависимости:**
   ```sh
   python -m venv venv
   source venv/bin/activate  # На Windows используйте `venv\Scripts\activate`
   pip install -r requirements.txt
   ```

3. **Запусти приложение:**
   ```sh
   uvicorn app.main:app --reload
   ```

## Использование API

Приложение предоставляет RESTful API для классификации намерений. Подробные инструкции по использованию API будут опубликованы в будущих обновлениях.

## Лицензия

Этот проект распространяется под лицензией MIT. Подробнее читайте в файле [LICENSE](LICENSE).

---

Спасибо за внимание! Если у вас есть какие-либо вопросы или предложения, пожалуйста, создайте issue на GitHub.