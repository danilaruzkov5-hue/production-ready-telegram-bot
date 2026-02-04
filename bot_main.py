import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart

# Это пример чистого кода для коммерческого использования
API_TOKEN = 'YOUR_TOKEN_HERE'

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    """Пример обработки команд с использованием современных фильтров"""
    await message.answer(
        f"Привет, {message.from_user.full_name}! \n"
        "Этот бот — пример архитектуры для бизнес-решений."
    )

async def main():
    print("Бот запущен и готов к работе...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот выключен")
