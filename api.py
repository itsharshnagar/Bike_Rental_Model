
from fastapi import FastAPI
from pydantic import BaseModel, Field
import pandas as pd
import joblib

# Initialize API
app = FastAPI(title="Bike Rental Prediction API")

# Load trained model
model = joblib.load("bike_model.joblib")


# Input data structure
class BikeInput(BaseModel):
    hour: int = Field(ge=0, le=23)
    temperature_c: float
    humidity_pct: float = Field(ge=0, le=100)
    windspeed_kmh: float = Field(ge=0)
    season: int = Field(ge=1, le=4)
    weather: int = Field(ge=1, le=4)
    weekday: int = Field(ge=0, le=6)
    holiday: int = Field(ge=0, le=1)
    workingday: int = Field(ge=0, le=1)


# Home route
@app.get("/")
def home():
    return {
        "message": "Bike Rental Prediction API is running"
    }


# Prediction route
@app.post("/predict")
def predict(data: BikeInput):

    newresult = pd.DataFrame([data.model_dump()])

    Result = model.predict(newresult)

    prediction = round(float(Result[0]))

    return {
        "Predicted Bike Rentals": prediction
    }
