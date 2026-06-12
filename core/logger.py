import logging

logger = logging.getLogger("bot")
logger.setLevel(logging.INFO)  # или DEBUG

formatter = logging.Formatter(
    "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

console_handler = logging.StreamHandler()
console_handler.setFormatter(formatter)

logger.addHandler(console_handler)
