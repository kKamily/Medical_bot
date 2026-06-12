from aiogram import Router, types, F
from aiogram.fsm.context import FSMContext
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from sqlalchemy import select

from core.db.database import async_session
from core.db.models import FAQ

router = Router()


@router.message(F.text == "❓ FAQ")
async def show_faq(message: types.Message, state: FSMContext):
    await send_faq_list(message)


async def send_faq_list(message_or_callback, edit=False):
    async with async_session() as session:
        result = await session.execute(select(FAQ))
        faqs = result.scalars().all()

    if not faqs:
        await message_or_callback.answer("Часто задаваемые вопросы пока отсутствуют.")
        return

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=f"❓ {faq.question}", callback_data=f"faq:{faq.id}")]
            for faq in faqs
        ]
    )

    if edit:
        await message_or_callback.message.edit_text("Выберите вопрос:", reply_markup=keyboard)
    else:
        await message_or_callback.answer("Выберите вопрос:", reply_markup=keyboard)


@router.callback_query(F.data.startswith("faq:"))
async def show_faq_answer(callback: types.CallbackQuery):
    faq_id = int(callback.data.split(":")[1])

    async with async_session() as session:
        result = await session.execute(select(FAQ).where(FAQ.id == faq_id))
        faq = result.scalar_one_or_none()

    if not faq:
        await callback.message.edit_text("Ответ не найден.")
        return

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🔙 Назад", callback_data="faq_back")]
        ]
    )

    await callback.message.edit_text(
        f"<b>❓ {faq.question}</b>\n\n💬 {faq.answer}",
        reply_markup=keyboard,
        parse_mode="HTML"
    )


@router.callback_query(F.data == "faq_back")
async def back_to_faq(callback: types.CallbackQuery):
    await send_faq_list(callback, edit=True)