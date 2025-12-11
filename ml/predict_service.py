import joblib
import numpy as np

model = joblib.load("ml/model.pkl")
scaler = joblib.load("ml/scaler.pkl")

def predict_signal(price: float, change_24h: float):
    X = np.array([[price, change_24h]])
    X_scaled = scaler.transform(X)
    pred = model.predict(X_scaled)[0]

    if pred == 1:
        return "COMPRA"
    elif pred == -1:
        return "VENDA"
    return "NEUTRO"