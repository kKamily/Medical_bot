from aiogram import BaseMiddleware
from aiogram.fsm.context import FSMContext
from aiogram.types import Message
from core.db.sql_queries import get_user
from core.states import Registration


class AuthMiddleware(BaseMiddleware):
    async def __call__(self, handler, event, data):
        if isinstance(event, Message):
            text = event.text or ""
            if text.startswith("/start"):
                return await handler(event, data)

            if event.contact is not None:
                return await handler(event, data)

            telegram_id = event.from_user.id
            state: FSMContext = data.get("state")

            # Разрешаем ввод ФИО, даже если пользователь ещё не в БД
            if state:
                current_state = await state.get_state()
                if current_state == Registration.waiting_for_fullname.state:
                    return await handler(event, data)

            user = await get_user(telegram_id)

            if not user:
                await event.answer("Вы не авторизованы. Введите /start, чтобы начать.")
                return

        return await handler(event, data)
