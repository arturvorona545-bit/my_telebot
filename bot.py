import asyncio
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.utils.keyboard import InlineKeyboardBuilder # Кнопки под сообщением

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

# 1. Главное меню с инлайн-кнопками
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    builder = InlineKeyboardBuilder()
    # callback_data — это "секретный код", который бот получит при нажатии
    builder.add(types.InlineKeyboardButton(
        text="Нажми меня!",
        callback_data="button_pressed")
    )
    builder.add(types.InlineKeyboardButton(
        text="Наш сайт",
        url="https://google.com")
    )

    await message.answer(
        "Привет! Я научился создавать кнопки под текстом. Попробуй:",
        reply_markup=builder.as_markup()
    )

# 2. Обработчик нажатия на кнопку (обработка callback)
@dp.callback_query(F.data == "button_pressed")
async def callback_handler(callback: types.CallbackQuery):
    # Редактируем старое сообщение, чтобы показать результат
    await callback.message.edit_text("Ура! Ты нажал на кнопку. Хочешь еще раз?")
    # Отправляем всплывающее уведомление (как пуш)
    await callback.answer("Кнопка сработала!", show_alert=False)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())