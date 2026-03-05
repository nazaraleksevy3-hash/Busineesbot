from aiogram import Router, types
from aiogram.filters import Command


start_router = Router()


@start_router.message(Command("start"))
async def start_command(message: types.Message):
    await message.reply(
        "<b>Вітаємо вас до бізнес-щоденника!</b>"   
        "\nНапишіть свою витрату ось так:"
        "<pre>150 ATB</pre> "
        "<a href='https://static.probusiness.io/480x320c/n/02/c/snimok_ekrana_2023-12-22_v_17.40.06.png'>\u200b</a>",
        parse_mode="html",
        link_preview_options=types.LinkPreviewOptions(show_above_text=True)
    )
