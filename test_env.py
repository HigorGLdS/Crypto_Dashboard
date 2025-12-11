# test_key.py
import os, requests
from dotenv import load_dotenv
load_dotenv()
KEY = os.getenv("COINGECKO_API_KEY")
print("KEY:", KEY)
headers = {"x-cg-pro-api-key": KEY, "x-cg-demo-api-key": KEY}
r = requests.get("https://api.coingecko.com/api/v3/ping", headers=headers)
print(r.status_code, r.text)