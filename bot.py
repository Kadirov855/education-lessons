import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

# Tokenni to'g'ridan-to me'yoriy matn sifatida kiritamiz
TOKEN = "8673921151:AAGpLPdYBpOC5a3KxWQyAH-hueHGp2jsBH4"

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("Salom, nima yordam  kerak?")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())