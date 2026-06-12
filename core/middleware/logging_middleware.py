from aiogram import BaseMiddleware
from aiogram.types import Message, CallbackQuery
from typing import Callable, Dict, Any, Awaitable

from core.logger import logger


class LoggingMiddleware(BaseMiddleware):
    async def __call__(
        self,
        handler: Callable[[Any, Dict[str, Any]], Awaitable[Any]],
        event: Message | CallbackQuery,
        data: Dict[str, Any]
    ) -> Any:
        user = event.from_user
        if isinstance(event, Message):
            content = event.text or f"[non-text message: {event.content_type}]"
        elif isinstance(event, CallbackQuery):
            content = f"[callback data: {event.data}]"
        else:
            content = "[unknown event]"

        logger.info(
            f"📥 Message from {user.id} | {user.full_name} | @{user.username}: {content}"
        )
        return await handler(event, data)
