from aiogram import Router, types, F
from aiogram.utils.keyboard import InlineKeyboardBuilder, InlineKeyboardButton

from data import add_data


write_router = Router()

CATEGORIES = [
    "🤸🏿‍♀️ Спорт",
    "🧦 Одежа"
]


@write_router.message()
async def start_command(message: types.Message):
    parts = message.text.split(maxsplit=1)

    if len(parts) != 2:
        await message.reply(
            text="Якийсь невідомий формат",
            parse_mode="html",
        )
        return

    cost, target = parts

    try:
        cost = float(cost.replace(",", "."))

    except Exception:
        await message.reply(
            text="Ціна повинна бути цифрою"
        )
        return


    if cost > 1_000_000_000:
        await message.reply(
            text="Не люблю міліонерів"
        )
        return

    if len(target) > 40:
        await message.reply(
            text="Давай якось корочше"
        )
        return

    await message.delete()

    keyboard = InlineKeyboardBuilder()
    for i, category in enumerate(CATEGORIES):
        keyboard.row(
            InlineKeyboardButton(
                text=category,
                callback_data=f"add:{i}:{cost}:{target}"
            )
        )

    await message.answer(
        text=f"<b>{target}</b>"
            f"\nЦіна: <code>{cost}</code>"
            f"\n\nОбери категорію"
            "<a href='https://st.depositphotos.com/2204592/2317/i/450/depositphotos_23171366-stock-photo-one-hundred-dollars-bill-isolated.jpg'>\u200b</a>",
        parse_mode="html",
        link_preview_options=types.LinkPreviewOptions(show_above_text=True),
        reply_markup=keyboard.as_markup()
    )


@write_router.callback_query(F.data.startswith("add"))
async def handle_category(callback: types.CallbackQuery):
    action, category_index, cost, target = callback.data.split(":")

    category = CATEGORIES[int(category_index)]
    cost = float(cost)

    add_data(callback.from_user.id, cost, target, category)

    keyboard = InlineKeyboardBuilder()

    await callback.message.edit_text(
        text=f"<b>{target}</b>"
             f"\nЦіна: <code>{cost}</code>"
             f"\nКатегорія: <code>{category}</code>"
             "\n\n<i>Дані сбережені</i>"
             "<a href='https://st.depositphotos.com/2204592/2317/i/450/depositphotos_23171366-stock-photo-one-hundred-dollars-bill-isolated.jpg'>\u200b</a>",
        parse_mode="html",
        link_preview_options=types.LinkPreviewOptions(show_above_text=True),
        reply_markup=keyboard.as_markup()
    )



