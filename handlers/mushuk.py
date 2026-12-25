from aiogram import types,filters,Router
rt = Router()
@rt.message(filters.Command("mushukcha","mushuk","mushuklar"))
async def mushukcha (msg:types.Message):
    await msg.answer_photo("https://puzzlefactory.com/animal-puzzle/235618-lisa-marion-jigsaw-puzzle")