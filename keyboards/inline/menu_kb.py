from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

menu = InlineKeyboardMarkup(row_width=3)


schedule_btn = InlineKeyboardButton(text='Расписание', callback_data='btn_schedule')
menu.insert(schedule_btn)

faq_btn = InlineKeyboardButton(text='FAQ', callback_data='btn_faq')
menu.insert(faq_btn)

support_btn = InlineKeyboardButton(text='Подержка', callback_data='btn_support')
menu.insert(support_btn)


