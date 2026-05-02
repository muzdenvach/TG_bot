import json
import re

from shop_db.shop_json import response_json


def sorted_beer(country, flag) -> dict:
    response = response_json(f'/{country}')

    beer = {
        i_beer["title"]: "".join(re.findall(r"\S\b", i_beer["alchool"]))
        for i_beer in json.loads(response.text)
    }
    beer_sorted = dict(sorted(beer.items(), key=lambda x: x[1], reverse=flag))

    return beer_sorted


def sorted_beer_custom(low: str, high: str, country) -> dict:
    beer = dict()
    response = response_json(f'/{country}')

    for i_beer in json.loads(response.text):
        i_beer_alc = "".join(re.findall(r"\S\b", i_beer["alchool"]))
        if "." in i_beer_alc:
            i_beer_alc.replace(".", ",")
        beer[i_beer["title"]] = float(i_beer_alc)

    beer_sorted = {i_key: i_val for i_key, i_val in beer.items() if float(low) <= i_val <= float(high)}

    return beer_sorted
