from database.db_action import db_update
from keyboards.inline.countries import country_search
from loader import bot
from states.user_inf import UserState
from utils.misc.answer import beer_sel
from utils.misc.sorted import sorted_beer, sorted_beer_custom


@bot.message_handler(commands=["custom"])
def start_message(message):
    bot.send_message(
        message.from_user.id,
        "Выдать алкоголь с необходимым градусом.\n"
        "В случае если не отобразился список стран, повторите команду. ",
        reply_markup=country_search()
    )
    bot.set_state(message.from_user.id, UserState.country_for_custom, message.chat.id)


@bot.callback_query_handler(state=UserState.country_for_custom, func=lambda country: True)
def get_country(message):
    bot.send_message(message.from_user.id,
                     "Минимальный градус алкоголя")
    with bot.retrieve_data(message.from_user.id, message.from_user.id) as us_state:
        us_state["country"] = message.data
    bot.set_state(message.from_user.id, UserState.low, message.from_user.id)


@bot.message_handler(state=UserState.low)
def get_country(message):
    bot.send_message(message.from_user.id,
                     "максимальный градус алкоголя")
    with bot.retrieve_data(message.from_user.id, message.from_user.id) as us_state:
        us_state["low"] = message.text
    bot.set_state(message.from_user.id, UserState.high, message.from_user.id)


@bot.message_handler(state=UserState.high)
def get_country(message):
    bot.send_message(message.from_user.id,
                     "Укажите кол-во товара для вывода (не больше 10)")
    with bot.retrieve_data(message.from_user.id, message.from_user.id) as us_state:
        us_state["high"] = message.text
    bot.set_state(message.from_user.id, UserState.product_num_custom, message.from_user.id)


@bot.message_handler(state=UserState.product_num_custom)
def start_message(message):
    if int(message.text) > 10:
        bot.send_message(
            message.from_user.id,
            f"Не верно.Какое количество товара(не больше 10) вам необходимо вывести?"
        )
    else:
        with bot.retrieve_data(message.from_user.id, message.from_user.id) as us_state:
            us_state["product_num"] = message.text

        beer = sorted_beer_custom(low=us_state["low"],
                                  high=us_state["high"],
                                  country=us_state["country"])

        beer_select = beer_sel(product_num=int(us_state["product_num"]), beer=beer)
        db_update(request_type="custom",
                  result=str(beer_select),
                  user_id=message.from_user.id)
        for i_prodict, product_alc in beer_select.items():
            bot.send_message(
                message.from_user.id,
                f"{i_prodict}:{product_alc}"
            )

    bot.set_state(message.from_user.id, UserState.zero, message.from_user.id)
