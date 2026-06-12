from aiogram import Router, types, F
from aiogram.fsm.context import FSMContext
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from core.db.sql_queries import get_appointments, get_appointments_by_id, delete_appointment, update_appointment, \
    get_appointment_by_id, get_specialists_by_type
from core.dto.InlineKeyboardPair import InlineKeyboardPair
from core.handlers import start
from core.states import MyAppointments, EditAppointment

router = Router()

DATES = ["2025-05-30", "2025-06-01", "2025-06-05"]


@router.message(F.text == "📋 Мои записи")
async def show_appointments(message: types.Message, state: FSMContext):
    records = await get_appointments(message.from_user.id)

    if not records:
        await message.answer("У вас нет активных записей.")
        await start.show_main_menu(message, state)
        return

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(
                text=f"{r.specialist_type.name} — {r.specialist.name} - {r.date}",
                callback_data=f"view:{r.appointment_id}"
            )] for r in records
        ]
    )
    await message.answer("Ваши записи:", reply_markup=keyboard)
    await state.set_state(MyAppointments.choosing_record)

@router.callback_query(F.data.startswith("view:"))
async def view_record(callback: types.CallbackQuery, state: FSMContext):
    record_id = int(callback.data.split(":")[1])
    await state.update_data(record_id=record_id)

    record = await get_appointment_by_id(record_id)

    if not record:
        await callback.message.edit_text("Запись не найдена.")
        return

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="✏️ Изменить", callback_data="edit")],
            [InlineKeyboardButton(text="❌ Отменить", callback_data="cancel")],
            [InlineKeyboardButton(text="🔙 Назад", callback_data="back_to_list")]
        ]
    )
    text = f"<b>Тип:</b> {record.specialist_type.name}\n<b>Специалист:</b> {record.specialist.name}\n<b>Дата:</b> {record.date}"
    await callback.message.edit_text(text, reply_markup=keyboard, parse_mode="HTML")
    await state.set_state(MyAppointments.viewing_record)

@router.callback_query(F.data == "cancel")
async def cancel_record(callback: types.CallbackQuery, state: FSMContext):
    data = await state.get_data()
    record_id = data.get("record_id")

    await delete_appointment(record_id)

    await callback.message.edit_text("Запись успешно отменена.")
    await start.show_main_menu(callback.message, state)

def create_inline_keyboard(items, prefix):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=item, callback_data=f"{prefix}:{item}")]
            for item in items
        ]
    )

def create_inline_keyboard_with_id(items, prefix):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=item.text, callback_data=f"{prefix}:{item.id}")]
            for item in items
        ]
    )

@router.callback_query(F.data == "edit")
async def edit_record(callback: types.CallbackQuery, state: FSMContext):
    await state.set_state(EditAppointment.choosing_specialist)
    data = await state.get_data()
    record_id = data.get("record_id")
    dto = await get_appointment_by_id(record_id)
    specialists = await get_specialists_by_type(dto.specialist_type_id)
    specialists_names = [InlineKeyboardPair(text=s.name, id=s.id) for s in specialists]

    await callback.message.edit_text(
        "Выберите нового специалиста:",
        reply_markup=create_inline_keyboard_with_id(specialists_names, "choose_specialist")
    )

@router.callback_query(F.data.startswith("choose_specialist_type:"))
async def choose_specialist_type(callback: types.CallbackQuery, state: FSMContext):
    specialist = callback.data.split(":")[1]
    await state.update_data(new_specialist=specialist)
    await state.set_state(EditAppointment.choosing_date)

    await callback.message.edit_text(
        "Теперь выберите новую дату:",
        reply_markup=create_inline_keyboard(DATES, "choose_date")
    )

@router.callback_query(F.data.startswith("choose_specialist:"))
async def choose_specialist(callback: types.CallbackQuery, state: FSMContext):
    specialist_id = callback.data.split(":")[1]
    await state.update_data(new_specialist_id=specialist_id)
    await state.set_state(EditAppointment.choosing_date)

    await callback.message.edit_text(
        "Теперь выберите новую дату:",
        reply_markup=create_inline_keyboard(DATES, "choose_date")
    )

@router.callback_query(F.data.startswith("choose_date:"))
async def choose_date(callback: types.CallbackQuery, state: FSMContext):
    new_date = callback.data.split(":")[1]
    data = await state.get_data()
    new_specialist_id = data.get("new_specialist_id")
    record_id = data.get("record_id")

    record = await get_appointment_by_id(record_id)
    if record:
        await update_appointment(record_id, new_date, int(new_specialist_id))

        await callback.message.edit_text("✅ Запись успешно обновлена!")
    else:
        await callback.message.edit_text("❌ Запись не найдена.")

    await start.show_main_menu(callback.message, state)

@router.callback_query(F.data == "back_to_list")
async def back_to_list(callback: types.CallbackQuery, state: FSMContext):
    await show_appointments(callback.message, state)
