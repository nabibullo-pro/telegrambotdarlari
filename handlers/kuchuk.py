from aiogram import types,filters,Router
rt = Router()
@rt.message(filters.Command("kuchukcha","kuchuk","kuchuklar"))
async def kuchukcha (msg:types.Message):
      await msg.answer_photo("https://storage.yandexcloud.net/promli-content-pictures/picture/0/6/1/5/5/9cedeec16c68bcb1.webp")