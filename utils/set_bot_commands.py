from aiogram.types import BotCommand


async def set_default_commands(dp):
    commands = (
        [
            BotCommand(command="start", description="Botni ishga tushurish"),
            BotCommand(command="help", description="Yordam"),
        ]
    )
    await dp.set_my_commands(commands)