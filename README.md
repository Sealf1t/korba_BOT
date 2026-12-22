<div align="center">

# 🤖 Telegram Bot Project

**Асинхронный Telegram-бот на aiogram 3.x с модульной архитектурой**

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![aiogram](https://img.shields.io/badge/aiogram-3.34-2CA5E0?style=for-the-badge&logo=telegram&logoColor=white)](https://github.com/aiogram/aiogram)
[![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge)]()

</div>

---

## 📋 О проекте

Telegram-бот, построенный на **aiogram 3.x** — современном полностью асинхронном фреймворке для Telegram Bot API. Проект использует модульную архитектуру с роутерами, FSM для управления состояниями и middleware для обработки запросов.

## 🛠️ Стек технологий

### 🐍 Python

| Параметр | Значение |
|----------|----------|
| **Версия** | 3.11+ |
| **Тип** | Язык программирования общего назначения |
| **Парадигма** | Мультипарадигменный (ООП, функциональный, процедурный) |
| **Runtime** | CPython |
| **Пакетный менеджер** | uv / pip |
| **Сайт** | [python.org](https://www.python.org/) |
| **Документация** | [docs.python.org](https://docs.python.org/3/) |

**Ключевые возможности Python:**

- ✅ Простой и читаемый синтаксис
- ✅ Богатая стандартная библиотека (`asyncio`, `typing`, `dataclasses`, `pathlib`)
- ✅ Аннотации типов (PEP 484) и статическая проверка через `mypy`
- ✅ Асинхронное программирование на `asyncio`
- ✅ Кроссплатформенность (Windows, Linux, macOS)
- ✅ Огромная экосистема пакетов на PyPI
- ✅ Поддержка виртуальных окружений (`venv`, `uv`)

### 🤖 aiogram

| Параметр | Значение |
|----------|----------|
| **Версия** | 3.34.0 |
| **Тип** | Асинхронный фреймворк для Telegram Bot API |
| **Архитектура** | asyncio + aiohttp |
| **Bot API** | 10.5 |
| **Репозиторий** | [github.com/aiogram/aiogram](https://github.com/aiogram/aiogram) |
| **Документация** | [docs.aiogram.dev](https://docs.aiogram.dev/) |

**Ключевые возможности aiogram:**

- ✅ Полностью асинхронная архитектура на `asyncio`
- ✅ Роутеры событий (Blueprints) для модульной организации кода
- ✅ Встроенный конечный автомат (FSM)
- ✅ Magic-фильтры для маршрутизации
- ✅ Middleware для входящих и исходящих запросов
- ✅ Поддержка вебхуков и Polling
- ✅ Интеграция i18n/l10n
- ✅ Автогенерация кода под новые версии Bot API

### 📦 Опциональные модули aiogram

| Модуль | Установка | Назначение |
|--------|-----------|------------|
| `fast` | `aiogram[fast]` | uvloop + aiodns для производительности |
| `redis` | `aiogram[redis]` | Хранилище FSM на Redis |
| `mongo` | `aiogram[mongo]` | Хранилище FSM на MongoDB |
| `proxy` | `aiogram[proxy]` | Поддержка SOCKS-прокси |
| `i18n` | `aiogram[i18n]` | Интернационализация (Babel) |
| `cli` | `aiogram[cli]` | CLI для генерации кода (butcher) |
| `signature` | `aiogram[signature]` | Криптографическая проверка подписей |

### 🧰 Инструменты разработки

| Инструмент | Назначение |
|------------|------------|
| **uv** | Менеджер пакетов и виртуальных окружений |
| **ruff** | Линтер и форматтер кода |
| **mypy** | Статическая проверка типов |
| **pytest** | Тестирование (с `pytest-asyncio`) |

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
