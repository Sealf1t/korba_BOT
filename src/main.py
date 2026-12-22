import json
import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import Update

from config import BOT_TOKEN
from handlers import register_routes


bot = Bot(token=BOT_TOKEN)

dp = Dispatcher()

register_routes(dp)


async def handler(event, context):
    print(f"{event=}")
    print(f"{context=}")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
