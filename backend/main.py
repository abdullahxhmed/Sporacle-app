from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import joblib
import pandas as pd
import os

from data import (
    MOCK_METRICS,
    MOCK_ALERTS,
    MOCK_TASKS,
    TRENDS_DATA,
    generate_sporcbot_response,
)

app = FastAPI(title="Sporacle API")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

# Try loading the model
model = None
MODEL_PATH = os.path.join(os.path.dirname(__file__), "mushroom_yield_model.pkl")
try:
    if os.path.exists(MODEL_PATH):
        model = joblib.load(MODEL_PATH)
except Exception as e:
    print(f"Warning: Could not load the model from {MODEL_PATH}. Error: {e}")

class ChatRequest(BaseModel):
    message: str

class PredictRequest(BaseModel):
    Variety_ID: int
    Temperature: float
    Humidity: float
    Airflow_Speed: float
    Light_Intensity: float
    Substrate_Moisture_Level: float
    Water_Quality_Index: float

@app.get("/api/metrics")
def get_metrics():
    return MOCK_METRICS

@app.get("/api/alerts")
def get_alerts():
    return MOCK_ALERTS

@app.get("/api/tasks")
def get_tasks():
    return MOCK_TASKS

@app.get("/api/trends")
def get_trends():
    return TRENDS_DATA

from data import TOTAL_STATS_HISTORY, MUSHROOM_VARIETIES

@app.get("/api/stats")
def get_stats():
    return TOTAL_STATS_HISTORY

@app.get("/api/varieties")
def get_varieties():
    return MUSHROOM_VARIETIES

@app.post("/api/chat")
def chat(request: ChatRequest):
    response = generate_sporcbot_response(request.message)
    return {"reply": response}

@app.post("/api/predict")
def predict_yield(request: PredictRequest):
    if not model:
        raise HTTPException(status_code=500, detail="Model is not loaded.")
    
    # Needs to match features: ['Variety_ID', 'Temperature (°C)', 'Humidity %', 'Airflow Speed (m/s)', 'Light Intensity (lux)', 'Substrate Moisture Level %', 'Water Quality Index']
    input_data = pd.DataFrame([{
        'Variety_ID': request.Variety_ID,
        'Temperature (°C)': request.Temperature,
        'Humidity %': request.Humidity,
        'Airflow Speed (m/s)': request.Airflow_Speed,
        'Light Intensity (lux)': request.Light_Intensity,
        'Substrate Moisture Level %': request.Substrate_Moisture_Level,
        'Water Quality Index': request.Water_Quality_Index
    }])

    try:
        prediction = model.predict(input_data)
        return {"predicted_yield": float(prediction[0])}
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Prediction error: {e}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
