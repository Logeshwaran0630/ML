from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pickle

app = FastAPI()

# ✅ FIX: Allow frontend requests (CORS)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load model
with open("model/model.pkl", "rb") as f:
    model = pickle.load(f)

# Optional home route
@app.get("/")
def home():
    return {"message": "API running 🚀"}

# Prediction route
@app.post("/predict-risk")
def predict(data: dict):
    features = [[
        data["rainfall"],
        data["temp"],
        data["humidity"],
        data["aqi"],
        data["traffic"],
        data["workers"]
    ]]

    prob = model.predict_proba(features)[0][1]

    return {
        "disruption_probability": float(prob),
        "risk_level": "HIGH" if prob > 0.6 else "LOW"
    }