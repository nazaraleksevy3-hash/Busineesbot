from aiogram import Router, types
from aiogram.filters import Command


from data import get_data

list_router=Router()





@list_router.message(Command("list"))
async def copy_data(message: types.Message):
    parts=[]
    rows=get_data(message.from_user.id)
    for row in rows:
        parts.append(f"{row['category']} - {row['target']}: {row['cost']}")

    history="\n".join(parts)

    await message.reply(
        text=history,
    link_preview_options = types.LinkPreviewOptions(show_above_text=True)
    )