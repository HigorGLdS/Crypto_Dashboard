# services/dashboard_service.py
from services.historical_api import get_historical_data

def get_dashboard_data(coins: list, days: int = 7):
    result = {}
    for coin in coins:
        data = get_historical_data(coin, days=days, vs_currency="usd")
        if not data:
            result[coin] = {"timestamps": [], "prices": [], "returns": []}
        else:
            result[coin] = data
    return result