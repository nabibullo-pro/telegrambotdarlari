import asyncio,logging


from aiogram import Bot, Dispatcher
from config.settings import token
from handlers.start import rt as start
from handlers.help import rt as help
from handlers.kuchuk import rt as kuchuk
from handlers.mushuk import rt as mushuk
dp = Dispatcher()

async def main() -> None:
    bot = Bot(token=token)

    dp.include_routers(
        start,
        help,
        kuchuk,
        mushuk,
    )
    await dp.start_polling(bot)



if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())