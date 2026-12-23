from aiogram import types,filters,Router
rt = Router()
@rt.message(filters.Command("start"))
async def oklokl (msg:types.Message):
    await msg.answer("Xush Kelibsiz")