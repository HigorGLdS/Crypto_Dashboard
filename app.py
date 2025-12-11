from flask import Flask, render_template, request, jsonify
from services.market_service import get_market_overview
from services.dashboard_service import get_dashboard_data
from services.converter_service import convert_currency
from ml.model_service import load_model, predict_signal

app = Flask(__name__, template_folder="templates", static_folder="static")

MODEL = load_model()  # may be None if no model saved

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/market")
def api_market():
    vs = request.args.get("vs", "usd")
    try:
        data = get_market_overview(vs_currency=vs)
        return jsonify(data)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/dashboard")
def api_dashboard():
    coins = request.args.get("coins", "")
    days = int(request.args.get("days", 7))
    if not coins:
        return jsonify({"error": "coins parameter missing"}), 400
    coin_list = [c.strip() for c in coins.split(",") if c.strip()]
    try:
        data = get_dashboard_data(coin_list, days=days)
        return jsonify(data)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/convert")
def api_convert():
    amount = float(request.args.get("amount", 1))
    frm = request.args.get("from", "USD")
    to = request.args.get("to", "BRL")
    try:
        result = convert_currency(amount, frm, to)
        return jsonify({"converted": result})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/predict", methods=["POST"])
def api_predict():
    payload = request.get_json()
    coin = payload.get("coin")
    price = payload.get("price")
    change24 = payload.get("price_change_24h")
    change7 = payload.get("price_change_7d")
    if not all([coin, price is not None, change24 is not None, change7 is not None]):
        return jsonify({"error": "Missing inputs (coin, price, price_change_24h, price_change_7d)"}), 400
    try:
        result = predict_signal(MODEL, coin, float(price), float(change24), float(change7))
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)