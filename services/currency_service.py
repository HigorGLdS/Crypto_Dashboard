import requests
import os

def convert_currency(amount, from_currency, to_currency):
    url = "https://api.exchangerate.host/convert"
    params = {"from": from_currency, "to": to_currency, "amount": amount}

    res = requests.get(url, params=params, timeout=10)
    data = res.json()

    return data.get("result", None)