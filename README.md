<div align="center">

# 🤖 Telegram Bot Project

**Асинхронный Telegram-бот на aiogram 3.x с модульной архитектурой**

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![aiogram](https://img.shields.io/badge/aiogram-3.34-2CA5E0?style=for-the-badge&logo=telegram&logoColor=white)](https://github.com/aiogram/aiogram)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge)]()

</div>

---

## 📋 О проекте

Telegram-бот, построенный на **aiogram 3.x** — современном полностью асинхронном фреймворке для Telegram Bot API. Проект использует модульную архитектуру с роутерами, FSM для управления состояниями и middleware для обработки запросов.

## 🛠️ Стек технологий

### Основные технологии

| Технология | Версия | Назначение | Ссылка |
|------------|--------|------------|--------|
| **Python** | 3.11+ | Язык разработки | [python.org](https://www.python.org/) |
| **aiogram** | 3.34.0 | Асинхронный фреймворк для Telegram Bot API | [github.com/aiogram/aiogram](https://github.com/aiogram/aiogram) |
| **asyncio** | stdlib | Асинхронный runtime | [docs.python.org](https://docs.python.org/3/library/asyncio.html) |
| **aiohttp** | 3.x | HTTP-клиент для запросов к API | [docs.aiohttp.org](https://docs.aiohttp.org/) |
| **Pydantic** | v2 | Валидация данных и модели | [docs.pydantic.dev](https://docs.pydantic.dev/) |

### Опциональные модули aiogram

| Модуль | Установка | Назначение |
|--------|-----------|------------|
| `fast` | `aiogram[fast]` | uvloop + aiodns для производительности |
| `redis` | `aiogram[redis]` | Хранилище FSM на Redis |
| `mongo` | `aiogram[mongo]` | Хранилище FSM на MongoDB |
| `proxy` | `aiogram[proxy]` | Поддержка SOCKS-прокси |
| `i18n` | `aiogram[i18n]` | Интернационализация (Babel) |
| `cli` | `aiogram[cli]` | CLI для генерации кода (butcher) |
| `signature` | `aiogram[signature]` | Криптографическая проверка подписей |

### Инструменты разработки

| Инструмент | Назначение |
|------------|------------|
| **uv** | Менеджер пакетов и виртуальных окружений |
| **ruff** | Линтер и форматтер кода |
| **mypy** | Статическая проверка типов |
| **pytest** | Тестирование (с `pytest-asyncio`) |
| **Sphinx** | Генерация документации |

## ✨ Возможности aiogram

- ✅ Полностью асинхронная архитектура на `asyncio` [citation:5][citation:14]
- ✅ Аннотации типов (PEP 484), совместимость с `mypy` [citation:5][citation:14]
- ✅ Роутеры событий (Blueprints) для модульной организации [citation:5][citation:14]
- ✅ Встроенный конечный автомат (FSM) [citation:5][citation:14]
- ✅ Мощные magic-фильтры для маршрутизации [citation:5][citation:14]
- ✅ Middleware для входящих обновлений и исходящих запросов [citation:5][citation:14]
- ✅ Поддержка вебхуков и Polling [citation:5]
- ✅ Интеграция i18n/l10n (GNU Gettext / Fluent) [citation:5][citation:14]
- ✅ Поддержка Bot API 10.5 (актуальная версия) [citation:3][citation:14]
- ✅ Автогенерация кода интеграции с Bot API [citation:5][citation:14]

## 📦 Установка

```bash
# Клонировать репозиторий
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>

# Создать виртуальное окружение (рекомендуется uv)
uv venv
source .venv/bin/activate  # Linux/macOS
# .venv\Scripts\activate   # Windows

# Установить зависимости
uv pip install -U aiogram
# или с дополнительными модулями:
uv pip install -U "aiogram[fast,redis,i18n]"
