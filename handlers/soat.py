from aiogram import Router, filters, types
from datetime import datetime

rt = Router()

@rt.message(filters.Command("soat"))
async def hgghghhg(msg: types.Message):
    hozir = datetime.now().strftime("%H:%M")
    await msg.answer(f"Hozir soat: {hozir}")




























