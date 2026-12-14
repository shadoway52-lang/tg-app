import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo
from aiogram.filters import CommandStart

bot = Bot(token="9212228747:AAHZgMKHOSYA6YhrL1KdmBgaet8p-i9go5k")
dp = Dispatcher()

@dp.message(CommandStart())
async def start(m: types.Message):
    kb = InlineKeyboardMarkup(inline_keyboard=[[
        InlineKeyboardButton(
            text="Проверить",
            web_app=WebAppInfo(url="https://shadowway52-lang.github.io/tg-app/")
        )
    ]])
    await m.answer("Нажмите кнопку для проверки", reply_markup=kb)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
