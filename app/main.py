import asyncio
import os

from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from dotenv import load_dotenv

from app.horoscope import get_horoscope

# Загружаем .env
load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Словарь знаков
SIGNS = {
    "овен": "aries",
    "телец": "taurus",
    "близнецы": "gemini",
    "рак": "cancer",
    "лев": "leo",
    "дева": "virgo",
    "весы": "libra",
    "скорпион": "scorpio",
    "стрелец": "sagittarius",
    "козерог": "capricorn",
    "водолей": "aquarius",
    "рыбы": "pisces",
}

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer(
        "Привет! Напиши свой знак зодиака (например: лев)"
    )


@dp.message()
async def handle_message(message: types.Message):
    user_text = message.text.lower().strip()

    if user_text not in SIGNS:
        await message.answer("Я не знаю такой знак. Попробуй ещё раз.")
        return

    sign = SIGNS[user_text]

    result = get_horoscope(sign)

    await message.answer(f"🔮 Гороскоп для {user_text}:\n\n{result}")


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())