from aiogram.filters.callback_data import CallbackData
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


class CategoryCBData(CallbackData, prefix="category"):
    category: str


class OrderCBData(CallbackData, prefix="order"):
    category: str


def generate_catalog_kb(catalog):
    keyboard = InlineKeyboardMarkup(inline_keyboard=[])

    for category_cb, category in catalog.items():
        keyboard.inline_keyboard.append(
            [
                InlineKeyboardButton(
                    text=category["text"],
                    callback_data=CategoryCBData(category=category_cb).pack()
                )
            ]
        )
    return keyboard


def generate_category_kb(category_cb: str):
    """Клавиатура на экране конкретной категории: заказать услугу или вернуться назад."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="Заказать",
                    callback_data=OrderCBData(category=category_cb).pack()
                )
            ],
            [
                InlineKeyboardButton(
                    text="Назад",
                    callback_data="catalog"
                )
            ],
        ]
    )
