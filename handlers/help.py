from aiogram import types,filters,Router
rt = Router()
@rt.message(filters.Command("help"))
async def lokal (msg:types.Message):
    await msg.answer("qanday yordam berolaman")