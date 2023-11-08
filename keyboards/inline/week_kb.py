from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

week = InlineKeyboardMarkup(row_width=2)

monday_btn = InlineKeyboardButton(text='Понедельник', callback_data='btn_monday')
week.insert(monday_btn)

tuesday_btn = InlineKeyboardButton(text='Вторник', callback_data='btn_tuesday')
week.insert(tuesday_btn)

wednesday_btn = InlineKeyboardButton(text='Среда', callback_data='btn_wednesday')
week.insert(wednesday_btn)

thursday_btn = InlineKeyboardButton(text='Четверг', callback_data='btn_thursday')
week.insert(thursday_btn)

friday_btn = InlineKeyboardButton(text='Пятница', callback_data='btn_friday')
week.insert(friday_btn)

saturday_btn = InlineKeyboardButton(text='Суббота', callback_data='btn_saturday')
week.insert(saturday_btn)

back_btn = InlineKeyboardButton(text='<<Назад', callback_data='btn_back')
week.insert(back_btn)
