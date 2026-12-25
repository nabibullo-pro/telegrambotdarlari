import asyncio,logging


from aiogram import Bot, Dispatcher
from config.settings import token
from handlers.start import rt as start
from handlers.help import rt as help
from handlers.kuchuk import rt as kuchuk
from handlers.mushuk import rt as mushuk
from handlers.tekshir import rt as tekshir
from handlers.user import rt as user
from handlers.soat import rt as soat
dp = Dispatcher()

async def main() -> None:
    bot = Bot(token=token)

    dp.include_routers(
        start,
        help,
        kuchuk,
        mushuk,
        tekshir,
        user,
        soat,
    )
    await dp.start_polling(bot)



if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())