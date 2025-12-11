# services/historical_api.py
import os, requests, pandas as pd
from dotenv import load_dotenv
load_dotenv()
API_KEY = os.getenv("COINGECKO_API_KEY")
BASE = "https://api.coingecko.com/api/v3"

def _headers():
    return {"Accept": "application/json", "x-cg-pro-api-key": API_KEY, "x-cg-demo-api-key": API_KEY}

def get_historical_data(coin_id: str, days: int = 7, vs_currency: str = "usd"):
    url = f"{BASE}/coins/{coin_id}/market_chart"
    params = {"vs_currency": vs_currency, "days": days, "interval": "hourly"}
    try:
        r = requests.get(url, params=params, headers=_headers(), timeout=12)
        r.raise_for_status()
        data = r.json()
        prices = data.get("prices", [])
        timestamps = [pd.to_datetime(p[0], unit="ms").isoformat() for p in prices]
        vals = [p[1] for p in prices]
        import numpy as np
        arr = np.array(vals, dtype=float)
        returns = (arr[1:] / arr[:-1] - 1).tolist()
        returns = [0.0] + returns
        return {"timestamps": timestamps, "prices": vals, "returns": returns}
    except Exception as e:
        print("historical_api error:", e)
        return None