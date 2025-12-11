# ml/model_service.py
import os, joblib, numpy as np

MODEL_PATH = "ml/model.pkl"

def load_model():
    if not os.path.exists(MODEL_PATH):
        print("ML model not found at ml/model.pkl — predictions will return N/A")
        return None
    try:
        model = joblib.load(MODEL_PATH)
        return model
    except Exception as e:
        print("load_model error:", e)
        return None

def predict_signal(model, coin, price, pct24, pct7):
    if model is None:
        return {"coin": coin, "recommendation": "N/A", "reason":"model not loaded"}
    try:
        X = np.array([[price, pct24, pct7]], dtype=float)
        pred = model.predict(X)[0]
        if isinstance(pred, (int,float)):
            rec = "COMPRA" if pred==1 else ("VENDA" if pred==-1 else "HOLD")
        else:
            rec = str(pred)
        return {"coin": coin, "recommendation": rec}
    except Exception as e:
        return {"coin": coin, "recommendation": "N/A", "error": str(e)}