import logging

from aiogram import types
from aiogram.dispatcher import FSMContext
from aiogram.dispatcher.filters import Command, Text
from aiogram.types import Message, CallbackQuery, ReplyKeyboardRemove

from loader import dp

from utils import take_schedule
from keyboards.inline.menu_kb import menu


@dp.callback_query_handler(text="btn_schedule")
async def schedule_call(callback_query: CallbackQuery):
    msg = take_schedule()
    await callback_query.message.edit_text(text=msg, reply_markup=menu)
    # await callback_query.message.edit_text("Выберете день недели", reply_markup=None)


@dp.callback_query_handler(text="btn_faq")
async def schedule_call(callback_query: CallbackQuery):
    msg = "Иди нахуй"
    await callback_query.message.edit_text(text=msg, reply_markup=menu)
    # await callback_query.message.edit_text("Выберете день недели", reply_markup=None)


@dp.callback_query_handler(text="btn_support")
async def schedule_call(callback_query: CallbackQuery):
    msg = "Ты не понял?"
    await callback_query.message.edit_text(text=msg, reply_markup=menu)
    # await callback_query.message.edit_text("Выберете день недели", reply_markup=None)
