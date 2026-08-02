import json, random, asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

BOT_TOKEN = "8673921151:AAGpLPdYBpOC5a3KxWQyAH-hueHGp2jsBH4" 
bot, dp = Bot(token=BOT_TOKEN), Dispatcher()


def get_dishes():
    try: return json.load(open("dishes.json", "r", encoding="utf-8"))
    except: return []

def save_dishes(data):
    json.dump(data, open("dishes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)

class AddDish(StatesGroup):
    waiting_for_name = State()
    waiting_for_photo = State()

@dp.message(Command("start"))
async def start(msg: types.Message):
    await msg.answer("Buyruqlar: /add - Qo'shish, /list - Ro'yxat, /random - Tanlash, /photo <№> - Rasm")

# --- /add (2 bosqich) ---
@dp.message(Command("add"))
async def add_start(msg: types.Message, state: FSMContext):
    await msg.answer("Taom nomini kiriting:")
    await state.set_state(AddDish.waiting_for_name)

@dp.message(AddDish.waiting_for_name)
async def add_name(msg: types.Message, state: FSMContext):
    await state.update_data(name=msg.text)
    await msg.answer("Rasm yuboring yoki /skip bosing:")
    await state.set_state(AddDish.waiting_for_photo)

@dp.message(AddDish.waiting_for_photo, F.photo | Command("skip"))
async def add_finish(msg: types.Message, state: FSMContext):
    data = await state.get_data()
    photo_id = msg.photo[-1].file_id if msg.photo else None
    
    dishes = get_dishes()
    dishes.append({"name": data["name"], "photo": photo_id})
    save_dishes(dishes)
    
    await state.clear()
    await msg.answer(f"✅ Qo'shildi: {data['name']} {'📷' if photo_id else ''}")

# --- /list ---
@dp.message(Command("list"))
async def list_dishes(msg: types.Message):
    dishes = get_dishes()
    if not dishes: return await msg.answer("Ro'yxat bo'sh.")
    
    text = "📋 Taomlar ro'yxati:\n" + "\n".join(
        f"{i}. {d['name']} {'📷' if d.get('photo') else ''}" 
        for i, d in enumerate(dishes, 1)
    )
    await msg.answer(text)

# --- /random ---
@dp.message(Command("random"))
async def random_dish(msg: types.Message):
    dishes = get_dishes()
    if not dishes: return await msg.answer("Ro'yxat bo'sh.")
    
    dish = random.choice(dishes)
    caption = f"🎲 Tanlandi: {dish['name']}"
    
    if dish.get("photo"):
        await msg.answer_photo(dish["photo"], caption=caption)
    else:
        await msg.answer(caption)

# --- BONUS: /photo <raqam> ---
@dp.message(Command("photo"))
async def get_photo(msg: types.Message):
    args = msg.text.split()
    dishes = get_dishes()
    
    if len(args) > 1 and args[1].isdigit():
        idx = int(args[1]) - 1
        if 0 <= idx < len(dishes):
            photo = dishes[idx].get("photo")
            if photo: return await msg.answer_photo(photo, caption=dishes[idx]["name"])
            return await msg.answer("❌ Bu taomda rasm yo'q.")
            
    await msg.answer("Tog'ri kiriting. Masalan: /photo 1")

if __name__ == "__main__":
    asyncio.run(dp.start_polling(bot))