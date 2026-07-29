import asyncio
import random
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

BOT_TOKEN = "8673921151:AAGpLPdYBpOC5a3KxWQyAH-hueHGp2jsBH4"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Yordam turlari ro'yxati
HELP_TYPES = [
    "Texnik yordam",
    "Axborot yordami",
    "Konsultatsiya",
    "Murojaat va takliflar"
]

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("Xush kelibsiz!")

@dp.message(Command("help"))
async def cmd_help(message: types.Message):
    await message.answer("/start, /help, /random, /list")

@dp.message(Command("random"))
async def cmd_random(message: types.Message):
    await message.answer(random.choice(HELP_TYPES))

@dp.message(Command("list"))
async def cmd_list(message: types.Message):
    text = "\n".join(HELP_TYPES)
    await message.answer(text)

if __name__ == "__main__":
    asyncio.run(dp.start_polling(bot))