from telebot.types import Message

import states

from config_data.config import default_commands
from loader import bot
from states.user_inf import UserState


@bot.message_handler(commands=["start"])
def bot_help(message: Message):
    bot.delete_state(message.from_user.id, message.chat.id)
    bot.send_message(message.from_user.id, "Бот приведён в изначальное состояние.")
    text = [f"/{command} - {desk}" for command, desk in default_commands]
    bot.reply_to(message, "\n".join(text))
