import os
from dotenv import load_dotenv, find_dotenv

if not find_dotenv():
    exit("Переменные окружения не загружены т.к отсутствует файл .env")
else:
    load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
RAPID_API_KEY = os.getenv("RAPID_API_KEY")
RAPID_API_HOST = os.getenv("RAPID_API_HOST")
default_commands = (
    ("start","Приводит бота в изначальное состояние"),
    ("history", "История запросов"),
    ("low", "Сортировка с наименее алкогольного напитка"),
    ("high", "Сортировка с самого алкогольного напитка"),
    ("custom", "Выдать алкоголь в заданных границах крепости"),
    ("help", "вывести справку"),
    ("echo", "проверка команд")

)
