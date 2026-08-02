import json, random, asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

BOT_TOKEN = "8673921151:AAGpLPdYBpOC5a3KxWQyAH-hueHGp2jsBH4" 

def load_dishes():
    try:
        with open("dishes.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_dishes(dishes):
    with open("dishes.json", "w", encoding="utf-8") as f:
        json.dump(dishes, f, ensure_ascii=False, indent=2)

DISHES = load_dishes()
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

class AddDish(StatesGroup):
    waiting_for_name = State()

# /start buyrug'i
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        "Salom! Men kechki ovqat tanlab beruvchi botman.\n\n"
        "Buyruqlar:\n"
        "/add - Yangi taom qo'shish\n"
        "/list - Taomlar ro'yxati\n"
        "/random - Tasodifiy taom tanlash\n"
        "/cancel - Amalni bekor qilish"
    )

# /cancel buyrug'i
@dp.message(Command("cancel"))
async def cmd_cancel(message: types.Message, state: FSMContext):
    if await state.get_state() is None:
        return await message.answer("Bekor qiladigan hech narsa yo'q.")
    await state.clear()
    await message.answer("Bekor qilindi.")

# /add buyrug'i
@dp.message(Command("add"))
async def cmd_add(message: types.Message, state: FSMContext):
    await message.answer("Qaysi taomni qo'shmoqchisiz?")
    await state.set_state(AddDish.waiting_for_name)

# Taom nomini qabul qilish
@dp.message(AddDish.waiting_for_name)
async def process_dish_name(message: types.Message, state: FSMContext):
    DISHES.append(message.text)
    save_dishes(DISHES)
    await state.clear()
    await message.answer(f"Qo'shildi: {message.text}")

# /list buyrug'i
@dp.message(Command("list"))
async def cmd_list(message: types.Message):
    if not DISHES:
        return await message.answer("Ro'yxat bo'sh. /add buyrug'i orqali taom qo'shing.")
    await message.answer("\n".join(f"{i+1}. {d}" for i, d in enumerate(DISHES)))


@dp.message(Command("random"))
async def cmd_random(message: types.Message):
    if not DISHES:
        return await message.answer("Ro'yxat bo'sh. Avval taom qo'shing.")
    await message.answer(f"Bugungi taom: {random.choice(DISHES)}")

if __name__ == "__main__":
    asyncio.run(dp.start_polling(bot))