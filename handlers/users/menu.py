from aiogram import types
from aiogram.dispatcher import FSMContext
from aiogram.dispatcher.filters import Command, Text
from aiogram.types import Message, CallbackQuery, ReplyKeyboardRemove

from keyboards.inline.menu_kb import menu
from keyboards.inline.week_kb import week
from loader import dp


@dp.message_handler(Command("i"))
async def show_items(message: Message):
    await message.answer(text="Меню",
                         reply_markup=menu)


@dp.callback_query_handler(text_contains='btn_schedule')
async def schedule_call(callback_query: CallbackQuery):
    await callback_query.message.edit_text("Выберете день недели",
                                           reply_markup=week)


@dp.callback_query_handler(text_contains=Text(equals=["btn_monday", "btn_tuesday"]))
async def schedule_call(callback_query: CallbackQuery):
    await callback_query.message.edit_text("идинахуй",
                                           reply_markup=menu)
