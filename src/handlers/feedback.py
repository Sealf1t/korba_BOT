import json
import os

from aiogram import F, Router, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from config import GROUP_CHAT_ID, ORDERS_TOPIC_ID
from handlers.catalog import CATALOG
from keyboards.ctalog import OrderCBData

router = Router()

# Простое файловое хранилище связки "сообщение в группе -> id клиента".
# Если заявок будет много и одновременно — стоит перейти на SQLite/Redis,
# но для старта файла достаточно.
MAPPING_FILE = "order_mapping.json"


class OrderStates(StatesGroup):
    waiting_details = State()


def _load_mapping() -> dict:
    if os.path.exists(MAPPING_FILE):
        with open(MAPPING_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def _save_mapping(mapping: dict) -> None:
    with open(MAPPING_FILE, "w", encoding="utf-8") as f:
        json.dump(mapping, f, ensure_ascii=False, indent=2)


@router.callback_query(OrderCBData.filter())
async def start_order(callback: types.CallbackQuery, callback_data: OrderCBData, state: FSMContext):
    category = CATALOG.get(callback_data.category)
    category_text = category["text"] if category else callback_data.category

    await state.update_data(category=category_text)
    await state.set_state(OrderStates.waiting_details)

    await callback.message.answer(
        f"Категория: {category_text}\n\n"
        "Напишите, пожалуйста, что именно вам нужно "
        "(детали заказа, удобное время, контакты для связи) одним сообщением — "
        "мы передадим его менеджеру."
    )
    await callback.answer()


async def _forward_to_group(message: types.Message, header_text: str) -> None:
    """Пересылает сообщение клиента в тему группы и сохраняет связку для /say."""
    header_msg = await message.bot.send_message(
        chat_id=GROUP_CHAT_ID,
        text=header_text,
        message_thread_id=ORDERS_TOPIC_ID or None,
    )
    copied_msg = await message.bot.copy_message(
        chat_id=GROUP_CHAT_ID,
        from_chat_id=message.chat.id,
        message_id=message.message_id,
        reply_to_message_id=header_msg.message_id,
        message_thread_id=ORDERS_TOPIC_ID or None,
    )

    # сохраняем обе связки — оператор может ответить рефом
    # как на служебное сообщение, так и на копию текста заявки
    mapping = _load_mapping()
    mapping[str(header_msg.message_id)] = message.from_user.id
    mapping[str(copied_msg.message_id)] = message.from_user.id
    _save_mapping(mapping)


@router.message(OrderStates.waiting_details)
async def receive_order_details(message: types.Message, state: FSMContext):
    data = await state.get_data()
    category_text = data.get("category", "не указана")
    await state.clear()

    user = message.from_user
    header_text = (
        f"🆕 Новая заявка\n"
        f"Категория: {category_text}\n"
        f"От: {user.full_name} (@{user.username or '—'}, id: {user.id})\n\n"
        f"Чтобы ответить клиенту — сделайте Reply на это сообщение "
        f"и напишите:\n/say текст ответа"
    )

    await _forward_to_group(message, header_text)
    await message.answer("Спасибо! Ваша заявка передана менеджеру, скоро с вами свяжутся.")


@router.message(F.chat.type == "private")
async def continue_conversation(message: types.Message):
    """Любое следующее сообщение клиента в личке — тоже уходит в группу,
    чтобы переписка продолжалась, а не обрывалась после первой заявки."""
    user = message.from_user
    header_text = (
        f"💬 Сообщение от {user.full_name} (@{user.username or '—'}, id: {user.id})\n"
        f"Чтобы ответить — Reply на это сообщение и напишите:\n/say текст ответа"
    )
    await _forward_to_group(message, header_text)


@router.message(Command("say"), F.chat.id == GROUP_CHAT_ID)
async def reply_to_client(message: types.Message):
    if not message.reply_to_message:
        await message.reply(
            "Команду /say нужно использовать как ответ (Reply) на сообщение с заявкой клиента."
        )
        return

    mapping = _load_mapping()
    user_id = mapping.get(str(message.reply_to_message.message_id))

    if user_id is None:
        await message.reply("Не нашёл клиента, связанного с этим сообщением.")
        return

    text = message.text.partition(" ")[2].strip()
    if not text:
        await message.reply("Добавьте текст ответа, например:\n/say Заявка принята, ждите звонка")
        return

    try:
        await message.bot.send_message(chat_id=user_id, text=text)
        await message.reply("Ответ отправлен клиенту ✅")
    except Exception as e:
        await message.reply(f"Не удалось отправить ответ: {e}")