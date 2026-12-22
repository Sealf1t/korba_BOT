import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN", "ТОКЕН БОТА")
if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN is not set in environment variables.")


GROUP_CHAT_ID = int(os.getenv("GROUP_CHAT_ID", "-1002611851897"))

# ID темы (топика) внутри супергруппы, куда будут падать все заявки.
ORDERS_TOPIC_ID = int(os.getenv("ORDERS_TOPIC_ID", "186710"))
