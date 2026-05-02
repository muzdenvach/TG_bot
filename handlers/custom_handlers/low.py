from database.db_action import db_update
from keyboards.inline.countries import country_search
from loader import bot
from states.user_inf import UserState
from utils.misc.answer import beer_sel
from utils.misc.sorted import sorted_beer


@bot.message_handler(commands=["low"])
def start_message(message):

    bot.send_message(
        message.from_user.id,
        "Выдать минимальное алкогольный напиток с из списка стран ниже.\n"
        "В случае если не появился список стран, повторите команду.",
        reply_markup=country_search()
    )
    bot.set_state(message.from_user.id, UserState.country_for_low, message.chat.id)


@bot.callback_query_handler(state=UserState.country_for_low, func=lambda country: True)
def get_country(message):
    bot.send_message(message.from_user.id,
                     "Укажите кол-во товара для вывода (не больше 10)")
    with bot.retrieve_data(message.from_user.id, message.from_user.id) as us_state:
        us_state["country"] = message.data
    bot.set_state(message.from_user.id, UserState.product_num_for_low, message.from_user.id)


@bot.message_handler(state=UserState.product_num_for_low)
def start_message(message):
    if message.text.isdigit:
        if int(message.text) > 10:
            bot.send_message(
                message.from_user.id,
                f"Не верно.Какое количество товара(не больше 10) вам необходимо вывести?"
            )
        else:
            with bot.retrieve_data(message.from_user.id, message.from_user.id) as us_state:
                us_state["product_num"] = message.text
            beer = sorted_beer(country=us_state["country"], flag=False)

            beer_select = beer_sel(product_num=int(us_state["product_num"]), beer=beer)
            db_update(request_type="low",
                      result=str(beer_select),
                      user_id=message.from_user.id)
            for i_prodict, product_alc in beer_select.items():
                bot.send_message(
                    message.from_user.id,
                    f"{i_prodict}:{product_alc}"
                )

        bot.set_state(message.from_user.id, UserState.zero, message.from_user.id)
