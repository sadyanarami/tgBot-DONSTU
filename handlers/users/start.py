from aiogram import types
from aiogram.dispatcher.filters.builtin import CommandStart

from keyboards.inline.menu_kb import menu

from loader import dp


@dp.message_handler(CommandStart())
async def bot_start(message: types.Message):
    await message.answer(
        f"Привет, {message.from_user.full_name}! Я - твой личный помощник в мире учебы и студенческой жизни. Я создан специально для того, чтобы облегчить твою адаптацию в новом окружении и помочь тебе справиться с любыми вопросами, которые могут возникнуть на пути к успеху. Со мной ты всегда будешь в курсе последних новостей и событий, сможешь получить полезные советы и рекомендации, а также найти ответы на самые разнообразные вопросы. Добро пожаловать в мир знаний и возможностей!",
        reply_markup=menu,
    )
