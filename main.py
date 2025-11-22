import asyncio
from os import getenv
from mistralai import Mistral

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message

from Tugmalar import btn,savollar

api_key = "6vYfmASOLtZKCXrvhYPyHUnqTUhPOHVw"
model = "mistral-medium-latest"
TOKEN = "8487114706:AAF5nuJHgXRfctqUnE3UL7OZ3KafX5HaBAo"

client = Mistral(api_key=api_key)
dp = Dispatcher()


# Command handler
@dp.message(Command("start"))
async def command_start_handler(message: Message) -> None:
    await message.answer(f"Salom {message.from_user.full_name}")
    await message.answer("""Bu botda Mistral AI ulangan. 
    Shuning uchun ozingizga qiziq bolgan savollarni yozishingiz mumkun""",reply_markup=btn)

@dp.message(F.text=="Kop uchraydigan savollar")
async def ags(message: Message) -> None:
    await message.answer(f"Menyu almashdi",reply_markup=savollar)

@dp.message(F.text=="Orqaga")
async def ags(message: Message) -> None:
    await message.answer(f"Menyu almashdi",reply_markup=btn)

@dp.message(F.text)
async def ags(message: Message) -> None:
    try:
        chat_response = client.chat.complete(
            model=model,
            messages=[
                {
                    "role": "user",
                    "content": f"{message.text}",
                },
            ]
        )
        await message.answer(chat_response.choices[0].message.content)
    except:
        await message.answer("Kechirasiz lekin men chunmadim qaytadan sorang yoki sorovni almashtiring.")



# Run the bot
async def main() -> None:
    print("Bot ishladi------------------------------------------>")
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
