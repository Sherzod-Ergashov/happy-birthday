from aiogram import types
from aiogram.filters.command import Command

from loader import dp


@dp.message_handler(Command(prefix="/help"))
async def bot_help(message: types.Message):
    text = ("Buyruqlar: ",
            "/start - Botni ishga tushirish",
            "/help - Yordam")
    
    await message.answer("\n".join(text))