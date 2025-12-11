import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("COINGECKO_API_KEY")

BASE_URL = "https://api.coingecko.com/api/v3"

HEADERS = {
    "accept": "application/json",
    "x-cg-api-key": API_KEY
}

def get_current_prices(coins: list, vs=["usd", "brl"]):
    if isinstance(vs, str):
        vs = [vs]

    ids = ",".join(coins)
    vs_currencies = ",".join(vs)

    url = f"{BASE_URL}/simple/price"
    params = {
        "ids": ids,
        "vs_currencies": vs_currencies,
        "include_24hr_change": True,
        "include_market_cap": True,
        "include_last_updated_at": True,
    }

    try:
        r = requests.get(url, params=params, headers=HEADERS)
        r.raise_for_status()
        return r.json()
    except Exception as e:
        print("Erro ao acessar CoinGecko:", e)
        return None