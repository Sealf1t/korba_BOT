from aiogram import F, Router, types

from keyboards.ctalog import CategoryCBData, generate_catalog_kb, generate_category_kb

router = Router()


CATALOG = {
    "Record": {
        "text":"Запись",
        "description":"Запись вокала",
        "records": [
            {
                "id": 1,
                "name": "Записи{}",
                "description": "Запись вокала на студии{}",
                "price": 1000,
            },
            {
                "id": 2,
                "name": "Записи{}",
                "description": "Запись вокала на студии + сведение(понятно, что такого не будет. Это для теста){}",
                "price": 3500,
            },
        ]
    },
    "Mixing": {
        "text":"Сведение",
        "description":"Сведение трека, или обработка бита",
        "mix": [
            {
                "id": 1,
                "name": "Сведение{}",
                "description": "Сведение трека{}",
                "price": 1500,
            },
            {
                "id": 2,
                "name": "Сведение{}",
                "description": "Сведение бита{}",
                "price": 1000,
            },
        ]
    },
    "Beat": {
        "text":"Бит",
        "description":"Создание битов",
        "create_beat":[
            {
                "id": 1,
                "name": "Создание бита{}",
                "description": "Создание бита на заказ{}",
                "price": 1000,
            },
        ]
    },
    "Acoustic_Panels":
    {"text":"Аккустические панели",
      "description":"Ручная работа по изготовлению шумопоглащающих панелей"
    },
}


@router.callback_query(F.data == "catalog")
@router.message(F.text == "Каталог")
async def catalog(update: types.Message | types.CallbackQuery):
    if isinstance(update, types.Message):
        await update.answer(
            "Наш каталог: ",
            reply_markup=generate_catalog_kb(CATALOG)
        )
    else:
        await update.message.edit_text(
            "Наш каталог: ",
            reply_markup=generate_catalog_kb(CATALOG)
        )


@router.callback_query(CategoryCBData.filter())
async def category_info(callback: types.CallbackQuery, callback_data: CategoryCBData):
    category = CATALOG.get(callback_data.category)

    await callback.message.edit_text(
        text=f"{category['description']}",
        reply_markup=generate_category_kb(callback_data.category)
    )
