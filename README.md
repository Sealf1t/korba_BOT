<div align="center">

# 🎙️ Vocal Studio Bot

**Telegram-бот для студии звукозаписи: каталог услуг, приём заявок и переписка с менеджером**

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![aiogram](https://img.shields.io/badge/aiogram-3.34-2CA5E0?style=for-the-badge&logo=telegram&logoColor=white)](https://github.com/aiogram/aiogram)
[![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge)]()

</div>

---

## 📋 О проекте

Бот для студии звукозаписи. Клиент открывает **каталог услуг** (запись вокала, сведение, создание битов, акустические панели), выбирает категорию и оформляет **заявку**. Заявка пересылается в **тему группы менеджеров**, а ответ менеджера через команду `/say` уходит клиенту в личку. Дальнейшая переписка клиента тоже транслируется в группу — диалог не обрывается после первой заявки.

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

**Что из Python реально используется в проекте:**

- ✅ **Аннотации типов** (`types.Message | types.CallbackQuery`, `dict`, `int | None`) — сигнатуры хендлеров и функций работы с mapping
- ✅ **`asyncio`** — весь бот асинхронный: `async def` хендлеры, `await message.answer(...)`, `asyncio.Lock` для защиты `order_mapping.json` от гонок
- ✅ **`isinstance`** — проверка типа `update` в каталоге (Message vs CallbackQuery)
- ✅ **`str.partition`** — разбор команды `/say текст` на команду и текст ответа
- ✅ **`json` + `os`** — файловое хранилище связки «сообщение в группе → id клиента»
- ✅ **`try/except`** — обработка ошибок отправки ответа клиенту (`send_message` может упасть, если клиент заблокировал бота)
- ✅ **`getenv`** — чтение `BOT_TOKEN`, `GROUP_CHAT_ID`, `ORDERS_TOPIC_ID` из окружения
- ✅ **f-строки** — формирование текста заявки и заголовков для группы

### 🤖 aiogram

| Параметр | Значение |
|----------|----------|
| **Версия** | 3.34.0 |
| **Тип** | Асинхронный фреймворк для Telegram Bot API |
| **Архитектура** | asyncio + aiohttp |
| **Bot API** | 10.5 |
| **Репозиторий** | [github.com/aiogram/aiogram](https://github.com/aiogram/aiogram) |
| **Документация** | [docs.aiogram.dev](https://docs.aiogram.dev/) |

**Что из aiogram реально используется в проекте:**

- ✅ **`Router`** — два роутера: `handlers/catalog.py` (каталог) и `handlers/feedback.py` (заявки и переписка)
- ✅ **`F` (magic-фильтры)** — `F.text == "Каталог"`, `F.data == "catalog"`, `F.chat.type == "private"`, `F.chat.id == GROUP_CHAT_ID`, `~F.text.startswith("/")`
- ✅ **`CallbackQuery` + `CallbackData`** — `CategoryCBData` для категорий каталога, `OrderCBData` для кнопки «Оформить заявку»
- ✅ **`FSMContext` + `StatesGroup`** — `OrderStates.waiting_details`: бот ждёт от клиента детали заявки одним сообщением
- ✅ **`Command`** — фильтр для `/say` в группе менеджеров
- ✅ **`message.bot.send_message` / `copy_message`** — пересылка заявки в тему группы (`message_thread_id=ORDERS_TOPIC_ID`)
- ✅ **`message.reply` / `message.reply_to_message`** — менеджер отвечает реплаем на сообщение бота, бот находит клиента по `message_id`
- ✅ **`message.edit_text`** — навигация по каталогу: сообщение редактируется, а не шлётся новое
- ✅ **`callback.answer()`** — снятие «часиков» с inline-кнопок
- ✅ **`html.bold`** — форматирование имени клиента в приветствии

### 📦 Модули aiogram

| Модуль | Где используется |
|--------|------------------|
| `aiogram.fsm.context` | `FSMContext` — состояние ожидания деталей заявки |
| `aiogram.fsm.state` | `State`, `StatesGroup` — описание состояния |
| `aiogram.filters` | `Command` — фильтр `/say` |
| `aiogram.types` | `Message`, `CallbackQuery` — типы апдейтов |

### 🧰 Инструменты разработки

| Инструмент | Назначение |
|------------|------------|
| **uv** | Менеджер пакетов и виртуальных окружений |
| **ruff** | Линтер и форматтер кода |
| **mypy** | Статическая проверка типов (аннотации уже есть) |
| **pytest** | Тестирование (с `pytest-asyncio`) |

## 📦 Установка

```bash
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>

uv venv
source .venv/bin/activate  # Linux/macOS
# .venv\Scripts\activate   # Windows

uv pip install -U aiogram
