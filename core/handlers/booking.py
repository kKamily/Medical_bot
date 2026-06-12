from aiogram import Router, types, F
from aiogram.fsm.context import FSMContext
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.fsm.state import StatesGroup, State

from core.db.models import Appointment
from core.db.sql_queries import save_appointment, get_specialist_type_by_name, get_specialists_by_type, \
    get_specialist_by_name, get_specialist_by_id
from core.handlers.start import show_main_menu
from core.keyboards.markups import show_start_booking_markup, show_choose_specialist_names

router = Router()

class Booking(StatesGroup):
    choosing_specialist = State()
    choosing_specialist_name = State()
    choosing_date = State()

@router.message(F.text == "📅 Запись к врачу")
async def start_booking(message: types.Message, state: FSMContext):
    keyboard = await show_start_booking_markup()
    await message.answer("Выберите тип специалиста:", reply_markup= keyboard)
    await state.set_state(Booking.choosing_specialist)

@router.message(Booking.choosing_specialist)
async def choose_specialist_name(message: types.Message, state: FSMContext):
    #await state.update_data(specialist=message.text)
    specialist_type = await get_specialist_type_by_name(message.text)
    await state.update_data(specialist_type=specialist_type.id)

    keyboard = await show_choose_specialist_names(specialist_type)
    await message.answer("Выберите специалиста:", reply_markup=keyboard)
    await state.set_state(Booking.choosing_specialist_name)


@router.message(Booking.choosing_specialist_name)
async def choose_date(message: types.Message, state: FSMContext):
    specialist = await get_specialist_by_name(message.text)
    await state.update_data(specialist=specialist.id)
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="2025-05-28"), KeyboardButton(text="2025-05-29")],
            [KeyboardButton(text="2025-05-30")],
            [KeyboardButton(text="Отмена")]
        ],
        resize_keyboard=True
    )
    await message.answer("Выберите дату приёма:", reply_markup=keyboard)
    await state.set_state(Booking.choosing_date)

@router.message(Booking.choosing_date, F.text.regexp(r"\d{4}-\d{2}-\d{2}"))
async def confirm_booking(message: types.Message, state: FSMContext):
    user_data = await state.get_data()
    specialist_type = user_data.get("specialist_type")
    specialist = user_data.get("specialist")
    date = message.text

    appointment = Appointment(
        user_id=message.from_user.id,
        specialist_type_id=specialist_type,
        specialist_id=specialist,
        date=date
    )

    await save_appointment(appointment)

    specialist_data = await get_specialist_by_id(specialist)
    await message.answer(f"Вы записаны к {specialist_data.name} на {date}.")
    await show_main_menu(message, state)

@router.message(F.text.lower() == "отмена")
async def cancel(message: types.Message, state: FSMContext):
    await state.clear()
    await message.answer("Запись отменена.")
    await show_main_menu(message, state)
