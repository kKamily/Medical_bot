from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def get_main_menu():
    buttons = [
        [KeyboardButton(text="📅 Запись к врачу")],
        [KeyboardButton(text="📋 Мои записи")],
        [KeyboardButton(text="❓ FAQ")],
        [KeyboardButton(text="🧠 Задать вопрос")],
    ]
    return ReplyKeyboardMarkup(keyboard=buttons, resize_keyboard=True)