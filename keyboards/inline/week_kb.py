from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


week = InlineKeyboardMarkup(row_width=2)

monday_btn = InlineKeyboardButton(
    text="Понедельник", callback_data="w:monday:Понедельник"
)
week.insert(monday_btn)

tuesday_btn = InlineKeyboardButton(text="Вторник", callback_data="w:tuesday:Вторник")
week.insert(tuesday_btn)

wednesday_btn = InlineKeyboardButton(text="Среда", callback_data="w:wednesday:Среда")
week.insert(wednesday_btn)

thursday_btn = InlineKeyboardButton(text="Четверг", callback_data="w:thursday:Четверг")
week.insert(thursday_btn)

friday_btn = InlineKeyboardButton(text="Пятница", callback_data="w:friday:Пятница")
week.insert(friday_btn)

saturday_btn = InlineKeyboardButton(text="Суббота", callback_data="w:saturday:Суббота")
week.insert(saturday_btn)

back_btn = InlineKeyboardButton(text="<<Назад", callback_data="btn_back")
week.insert(back_btn)
