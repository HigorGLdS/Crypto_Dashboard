# services/market_service.py
import os, requests
from dotenv import load_dotenv
load_dotenv()
API_KEY = os.getenv("COINGECKO_API_KEY")
BASE = "https://api.coingecko.com/api/v3"

TOP5 = ["bitcoin","ethereum","solana","ripple","cardano"]

def _headers():
    return {"Accept":"application/json","x-cg-pro-api-key":API_KEY,"x-cg-demo-api-key":API_KEY}

def get_market_overview(vs_currency="usd"):
    try:
        url = f"{BASE}/coins/markets"
        params = {
            "vs_currency": vs_currency,
            "ids": ",".join(TOP5),
            "order": "market_cap_desc",
            "per_page": len(TOP5),
            "page": 1,
            "sparkline": False,
            "price_change_percentage": "24h,7d,30d"
        }
        r = requests.get(url, params=params, headers=_headers(), timeout=12)
        r.raise_for_status()
        data = r.json()
        if not data:
            raise RuntimeError("Empty from CoinGecko")
        return data
    except Exception as e:
        print("CoinGecko market error:", e, " — trying Binance fallback")
        # simple Binance fallback (limited data)
        return _binance_fallback(vs_currency)

def _binance_fallback(vs_currency):
    # Binance returns in USD via symbol-price; map top5 to symbols
    mapping = {"bitcoin":"BTCUSDT","ethereum":"ETHUSDT","solana":"SOLUSDT","ripple":"XRPUSDT","cardano":"ADAUSDT"}
    items = []
    try:
        for coin,id in mapping.items():
            url = f"https://api.binance.com/api/v3/ticker/24hr?symbol={id}"
            r = requests.get(url, timeout=8)
            r.raise_for_status()
            d = r.json()
            price = float(d.get("lastPrice", 0.0))
            change_pct = float(d.get("priceChangePercent", 0.0))
            items.append({
                "id": coin,
                "symbol": id.replace("USDT","").lower(),
                "name": coin.capitalize(),
                "current_price": price if vs_currency=="usd" else price, # conversion handled by convert endpoint
                "market_cap": None,
                "price_change_percentage_24h": change_pct,
                "price_change_percentage_7d_in_currency": None,
                "price_change_percentage_30d_in_currency": None
            })
        return items
    except Exception as e:
        print("Binance fallback error:", e)
        return []