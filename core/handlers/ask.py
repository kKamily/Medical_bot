import datetime
import os

from aiogram.fsm.state import State, StatesGroup
from aiogram import Router, F
from aiogram.types import Message, ReplyKeyboardRemove, ReplyKeyboardMarkup, KeyboardButton
from aiogram.fsm.context import FSMContext
from openai import OpenAI, OpenAIError

from core.db.models import AILog
from core.db.sql_queries import log_ai_answer
from core.logger import logger

class AskState(StatesGroup):
    asking = State()

ask_router = Router()

@ask_router.message(F.text == "🧠 Задать вопрос")
async def start_faq(message: Message, state: FSMContext):
    await state.set_state(AskState.asking)
    await message.answer("🧠 Пожалуйста, введите ваш медицинский вопрос:", reply_markup=ReplyKeyboardRemove())

@ask_router.message(AskState.asking)
async def process_faq(message: Message, state: FSMContext):
    user_question = message.text.strip()
    if not user_question:
        await message.answer("Введите корректный вопрос.")
        return

    await message.answer("🔍 Обрабатываю вопрос...")

    current_state = await state.get_state()

    if current_state is None:
        await message.answer("Пожалуйста, выберите действие из меню ⬇️")
        return

    await message.answer("🔍 Ищу ответ, подождите...")
    answer = get_answer(user_question)

    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Отмена")]
        ],
        resize_keyboard=True
    )
    ailog = AILog(
        user_tg_id=message.from_user.id,
        question=user_question,
        answer=answer
    )
    await log_ai_answer(ailog)
    await message.answer(f"📌 Ответ: {answer}", reply_markup=keyboard)


def get_answer(text: str):
    try:
        client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=os.getenv('OPENAPI_KEY'),
        )

        completion = client.chat.completions.create(
            extra_body={},
            #model="google/gemma-3n-e4b-it:free",
            model="mistralai/devstral-small:free",
            messages=[
                {
                    "role": "user",
                    "content": f"{text}. ответь кратко. если вопрос не связан с медициной - не отвечай на него, скажи что можешь отвечать только на вопросы связанные с медициной"
                }
            ]
        )
        #completion.
        answer = completion.choices[0].message.content
        logger.info(completion.choices[0].message.content)
    except OpenAIError as e:
        logger.error(e)
        answer = "Ошибка при поиске ответа, попробуйте снова"
    return answer