import json
import requests
from config_data import config


def response_json(break_point=""):
    url = f"https://beers-list.p.rapidapi.com/beers{break_point}"

    headers = {
        "X-RapidAPI-Key": config.RAPID_API_KEY,
        "X-RapidAPI-Host": config.RAPID_API_HOST
    }

    return requests.get(url, headers=headers)

