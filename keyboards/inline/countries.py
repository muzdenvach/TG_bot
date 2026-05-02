from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

from shop_db import seаrch_country


def country_search():

    keyboard = InlineKeyboardMarkup()
    button_list = [
        InlineKeyboardButton(text=i_country, callback_data=i_country)
        for i_country in seаrch_country.search()
    ]
    for i_button in button_list:
        keyboard.add(i_button)
    return keyboard

