from telebot.handler_backends import State, StatesGroup


class UserState(StatesGroup):
    low = State()
    high = State()
    country_for_low = State()
    country_for_high = State()
    country_for_custom = State()
    product_num_for_low = State()
    product_num_for_high = State()
    product_num_custom = State()
    zero = State()
