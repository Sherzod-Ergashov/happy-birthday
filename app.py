import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from data import config
from utils import on_startup_notify
from utils.set_bot_commands import set_default_commands


async def on_startup(bot: Bot) -> None:
    # Birlamchi komandalar (/star va /help)
    await set_default_commands(bot)

    # Bot ishga tushgani haqida adminga xabar berish
    await on_startup_notify(bot)


async def main():
    bot = Bot(token=config.BOT_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp = Dispatcher()
    # ❗ Startup ishlarini pollingdan oldin bajaramiz
    await on_startup(bot)

    # ❗ Endi botni ishga tushiramiz
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
