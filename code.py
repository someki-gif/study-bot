# I won't use dotenv, if you're a developer, this version isn't safe for publication (hide your bot token at all cost!!1)
# я не использую здесь dotenv, если Вы разработчик, эта версия не безопасна для публикации (прячьте Свой токен любой ценой!!1)

# Bot token can be obtained via https://t.me/BotFather
# Токен бота можно получить тут: https://t.me/BotFather

# imports
# импорты

import asyncio
import logging
from aiogram import Bot, Dispatcher, F, Router
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton


# Variables
# Переменные

logging.basicConfig(level=logging.INFO)
# bot = Bot(token='INSERT BOT TOKEN HERE. ВСТАВЬТЕ ТОКЕН СЮДА.')
bot = Bot(token="9008855740:AAFQoliT1uhNDc0K8bbRT0yib9YbsDnFr1A")
dp=Dispatcher()
rt=Router()


#handlers, def functions
#Хэндлеры, def функции

# keyboard devising
# создание клавиатуры
def get_language_keyboard() -> InlineKeyboardMarkup:
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="🇷🇺 Русский", callback_data="lang_ru"),
                InlineKeyboardButton(text="🇬🇧 English", callback_data="lang_en"),
            ]
        ]
    )
    return keyboard


# /start handler.
# хэндлер /start.

@dp.message(CommandStart())
async def cmd_start(message: Message):
    username_fromuser = message.from_user.full_name
    await message.answer(text=f"Привет {username_fromuser}! Выбери язык / Hello {username_fromuser}! Choose your language:", reply_markup=get_language_keyboard(),)


# Callback
# Колбэк
@dp.callback_query(F.data.startswith("lang_"))
async def process_language_select(callback: CallbackQuery):
    if callback.data == "lang_ru":
        await callback.message.edit_text("Отлично! Выбран русский язык 🇷🇺")
    elif callback.data == "lang_en":
        await callback.message.edit_text("Great! English language selected 🇬🇧")
    await callback.answer()

# bot launch
# Запуск бота
async def main():
    print("Бот запущен...\nBot launched...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())