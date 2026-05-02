from shop_db.shop_json import response_json
import json


def search():
    return {i_title["country"] for i_title in response_json().json()}
