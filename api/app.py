from fastapi import FastAPI
from fastapi.responses import Response
from prometheus_client import Counter, Histogram, generate_latest
import pandas as pd
import joblib
import time

app = FastAPI()

# Load trained model
model = joblib.load("model/model.pkl")

# Prometheus metrics
REQUEST_COUNT = Counter(
    "prediction_requests_total",
    "Total number of prediction requests"
)

REQUEST_LATENCY = Histogram(
    "prediction_latency_seconds",
    "Latency of prediction requests"
)


@app.get("/")
def home():
    return {"status": "Fraud Detection API Running"}


@app.post("/predict")
def predict(data: dict):

    start = time.time()

    REQUEST_COUNT.inc()

    df = pd.DataFrame([data])

    prediction = model.predict(df)[0]
    probability = model.predict_proba(df)[0][1]

    REQUEST_LATENCY.observe(time.time() - start)

    return {
        "prediction": int(prediction),
        "fraud_probability": float(probability)
    }


@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type="text/plain")