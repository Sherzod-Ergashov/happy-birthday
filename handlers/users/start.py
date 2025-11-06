from aiogram import types
from aiogram.filters.command import Command

from loader import dp


@dp.message_handler(Command(prefix="/start"))
async def bot_start(message: types.Message):
    await message.answer(f"Salom, {message.from_user.full_name}!")
