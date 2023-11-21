import logging

from aiogram import types
from aiogram.dispatcher import FSMContext
from aiogram.dispatcher.filters import Command, Text
from aiogram.types import Message, CallbackQuery, ReplyKeyboardRemove

from keyboards.inline.menu_kb import menu
from keyboards.inline.week_kb import week
from keyboards.inline.callback_datas import day_callback
from loader import dp

from ics import Calendar
import arrow
import requests
from threading import Thread
from datetime import datetime


async def schedule():
    url = "https://edu.donstu.ru/api/Rasp?idGroup=50895&iCal=true"
    c = Calendar(requests.get(url).text)
    today = datetime.today()
    first_day = arrow.get("2023-11-20")
    last_day = arrow.get("2023-11-21")
    e = list(c.timeline.included(first_day, last_day))
    logging.info(f"{e=}")
    e = str(e)
    await e


@dp.message_handler(Command("i"))
async def show_items(message: Message):
    await message.answer(text="Меню", reply_markup=menu)


@dp.callback_query_handler(text="btn_schedule")
async def schedule_call(callback_query: CallbackQuery):
    t1 = Thread(target=schedule)
    await callback_query.message.answer(text=t1)
    # await callback_query.message.edit_text("Выберете день недели", reply_markup=None)


@dp.callback_query_handler(Text(startswith="w"))
async def schedule_call(callback_query: CallbackQuery):
    day = callback_query.data
    logging.info(f"{day=}")
    await callback_query.message.edit_text(f"{day}", reply_markup=None)


@dp.callback_query_handler(text="btn_back")
async def schedule_call(callback_query: CallbackQuery):
    await callback_query.message.edit_text(text="Меню", reply_markup=menu)
