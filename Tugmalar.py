from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

btn=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Kop uchraydigan savollar")]
],resize_keyboard=True)

savollar=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Bu ai nima qila oladi")],
    [KeyboardButton(text="Python haqida malumot ber")],
    [KeyboardButton(text="Bu ai da limit yoki cheklovlar bormi")],
    [KeyboardButton(text="Orqaga")],
],)