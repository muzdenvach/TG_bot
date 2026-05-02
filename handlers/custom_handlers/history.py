from database.db_action import db_get
from loader import bot


@bot.message_handler(commands=["history"])
def start_message(message):
    counter = 0
    bot.send_message(
        message.from_user.id,
        "Ваша история запросов:"
    )

    for i, j in enumerate(reversed(db_get(message.from_user.id))):
        if counter < 10:
            counter += 1
            bot.send_message(
                message.from_user.id,
                f"Номер запроса: {j[0]}, тип запроса: {j[1][0]}, "
                f"результат запроса:{j[1][1]}"
            )
        else:
            return
