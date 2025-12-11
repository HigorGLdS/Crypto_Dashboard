# services/converter_service.py
import requests

def convert_currency(amount: float, frm: str, to: str):
    url = "https://api.exchangerate.host/convert"
    params = {"from": frm.upper(), "to": to.upper(), "amount": amount}
    r = requests.get(url, params=params, timeout=8)
    r.raise_for_status()
    data = r.json()
    return data.get("result")