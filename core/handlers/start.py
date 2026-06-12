from aiogram import types, Router, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove
from core.db.models import User
from core.db.sql_queries import get_user, save_user
from core.keyboards.main_menu import get_main_menu
from core.states import MainMenu, Registration

router = Router()

@router.message(Command("start"))
async def start(message: types.Message, state: FSMContext):
    user = await get_user(message.from_user.id)
    if not user:
        keyboard = ReplyKeyboardMarkup(
            keyboard=[
                [KeyboardButton(text="Отправить номер", request_contact=True)]
            ],
            resize_keyboard=True
        )
        await message.answer("Добро пожаловать! Пожалуйста, отправьте ваш номер телефона.", reply_markup=keyboard)
    else:
        await show_main_menu(message, state)

@router.message(F.contact)
async def contact(message: types.Message, state: FSMContext):
    existing = await get_user(message.from_user.id)
    if existing:
        await message.answer("Вы уже зарегистрированы.")
        await show_main_menu(message, state)
        return

    await state.update_data(
        phone=message.contact.phone_number,
        telegram_id=message.from_user.id,
        username=message.from_user.username,
        first_name=message.from_user.first_name,
        last_name=message.from_user.last_name
    )

    await message.answer("Спасибо! Теперь введите ваше ФИО (например: Иванов Иван Иванович):", reply_markup=ReplyKeyboardRemove())
    await state.set_state(Registration.waiting_for_fullname)

@router.message(Registration.waiting_for_fullname)
async def fullname_received(message: types.Message, state: FSMContext):
    data = await state.get_data()

    await save_user(User(
        telegram_id=data["telegram_id"],
        phone=data["phone"],
        username=data.get("username"),
        first_name=data.get("first_name"),
        last_name=data.get("last_name"),
        full_name=message.text
    ))

    await message.answer("Вы успешно зарегистрированы!")
    await show_main_menu(message, state)

async def show_main_menu(message: types.Message, state: FSMContext):
    await message.answer("Выберите действие:", reply_markup=get_main_menu())
    await state.set_state(MainMenu.menu)
