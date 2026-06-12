from aiogram.fsm.state import StatesGroup, State

class MainMenu(StatesGroup):
    menu = State()

class Registration(StatesGroup):
    waiting_for_fullname = State()

class MyAppointments(StatesGroup):
    choosing_record = State()
    viewing_record = State()

class EditAppointment(StatesGroup):
    choosing_specialist = State()
    choosing_date = State()