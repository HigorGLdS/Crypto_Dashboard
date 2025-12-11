from services.crypto_api import get_current_prices

def check_alerts(watchlist: dict, vs=["usd", "brl"]):
    """
    watchlist = {
        "bitcoin": {"min": 34000, "max": 38000},
        "ethereum": {"min": 2000, "max": 2500}
    }
    """
    prices = get_current_prices(list(watchlist.keys()), vs=vs)
    triggered = []

    if not prices:
        return triggered

    for coin, rules in watchlist.items():
        if coin not in prices:
            continue

        current = prices[coin]["usd"]

        if current <= rules["min"]:
            triggered.append((coin, current, "BAIXO"))
        if current >= rules["max"]:
            triggered.append((coin, current, "ALTO"))

    return triggered