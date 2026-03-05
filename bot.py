
import aiogram
from routers import root_router

bot = aiogram.Bot(token='8481147091:AAFJJ6bDMSFeHSIrEHBECx3PF0m6FqZ04t0')
dp = aiogram.Dispatcher()


async def run_bot():
    dp.include_router(root_router)

    await dp.start_polling(bot)
