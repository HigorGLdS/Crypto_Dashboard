import numpy as np
import pandas as pd
import joblib
from services.historical_api import fetch_historical

COINS = ["bitcoin", "ethereum", "cardano", "binancecoin", "dogecoin"]


def gather_data(days=60):
    print("\n🔍 Coletando dados...")

    X = []
    y = []

    for coin in COINS:
        print(f"➡ Baixando histórico de {coin}...")

        df = fetch_historical(coin, days=days)

        if df is None or len(df) < 20:
            print(f"❌ Histórico insuficiente para {coin}\n")
            continue

        df["target"] = df["price"].shift(-1)
        df.dropna(inplace=True)

        for _, row in df.iterrows():
            X.append([row["price"], row["price_return"]])
            y.append(row["target"])

        print(f"✔ Dados coletados: {len(df)} linhas\n")

    if not X:
        raise RuntimeError("Nenhum dado coletado. Verifique limite da API.")

    return np.array(X), np.array(y)


def train_and_save():
    print("\n🚀 Treinando modelo ML de previsão...")

    X, y = gather_data(days=60)

    from sklearn.ensemble import RandomForestRegressor

    model = RandomForestRegressor(n_estimators=120, random_state=42)
    model.fit(X, y)

    joblib.dump(model, "ml/model.pkl")

    print("\n📦 Modelo salvo em ml/model.pkl")
    print("✅ Treinamento finalizado\n")


if __name__ == "__main__":
    train_and_save()