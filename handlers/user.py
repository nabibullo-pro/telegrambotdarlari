from aiogram import types,filters,Router
import datetime
rt=Router()
@rt.message(filters.Command("user"))
async def hhhhh(msg: types.Message):
    info = msg.from_user
    n = f"ism: {info.first_name}\n"
    n += f"id: {info.id}\n"
    n += f"username: @{info.username}\n"
    if info.last_name:
        n += f"familya: {info.last_name}\n"
    else:
        n += f"familya: mavjud emas\n"
    await msg.reply(n)
























































