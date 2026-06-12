from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

from core.db.models import SpecialistTypes
from core.db.sql_queries import get_specialist_types, get_specialists_by_type
from core.logger import logger

def show_dates_markup():
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="2025-05-30")],
            [KeyboardButton(text="2025-06-01")],
            [KeyboardButton(text="2025-06-05")]
        ],
        resize_keyboard=True
    )
    return keyboard

async def show_start_booking_markup():
    types = await get_specialist_types()

    buttons = [[KeyboardButton(text=s.name)] for s in types]
    logger.info(types)
    buttons.append([KeyboardButton(text="Отмена")])

    keyboard = ReplyKeyboardMarkup(
        keyboard=buttons,
        resize_keyboard=True
    )
    return keyboard

async def show_choose_specialist_names(specialist_type: SpecialistTypes):
    specialists = await get_specialists_by_type(specialist_type.id)

    buttons = [[KeyboardButton(text=s.name)] for s in specialists]
    logger.info(specialists)
    buttons.append([KeyboardButton(text="Отмена")])

    keyboard = ReplyKeyboardMarkup(
        keyboard=buttons,
        resize_keyboard=True
    )
    return keyboard