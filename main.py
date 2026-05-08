import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart

# Вместо 'ВАШ_ТОКЕН' вставьте токен, который дал @BotFather
TOKEN = '8573080560:AAEEBkS7EZnzUiFzUJN59uaSEEVi4K0t6ZU'

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Обработка команды /start
@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    await message.answer("Привет! Я твой бот на aiogram, установленный в PyCharm!")

# Эхо-режим: отвечает вашим же текстом
@dp.message()
async def echo(message: types.Message):
    await message.answer(f"Ты написал: {message.text}")

async def main():
    print("Бот запущен и готов к работе...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот выключен")