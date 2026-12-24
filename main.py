from fastapi import FastAPI
from pydantic import BaseModel, Field
import pandas as pd
import joblib

app = FastAPI(title="Mumbai House Price Prediction API", version="1.0.0")

# Load the saved model
model = joblib.load("mumbai_house_price_model.pkl")

FEATURE_COLUMNS = [
    "square_feet",
    "no_of_rooms",
    "no_of_floors",
    "age",
    "distance_from_airport",
    "distance_from_railwaystation",
    "distance_from_nearest_NH",
    "parking_slots_area",
]

class HouseFeatures(BaseModel):
    square_feet: int = Field(..., gt=0, json_schema_extra={"example": 2000})
    no_of_rooms: int = Field(..., ge=1, json_schema_extra={"example": 3})
    no_of_floors: int = Field(..., ge=0, json_schema_extra={"example": 2})
    age: int = Field(..., ge=0, json_schema_extra={"example": 5})
    distance_from_airport: int = Field(..., ge=0, json_schema_extra={"example": 12})
    distance_from_railwaystation: int = Field(..., ge=0, json_schema_extra={"example": 4})
    distance_from_nearest_NH: int = Field(..., ge=0, json_schema_extra={"example": 2})
    parking_slots_area: int = Field(..., ge=0, json_schema_extra={"example": 300})

@app.get("/")
def root():
    return {"message": "Mumbai House Price Prediction API is running!"}

@app.post("/predict")
def predict_price(features: HouseFeatures):
    input_df = pd.DataFrame([features.model_dump()], columns=FEATURE_COLUMNS)
    predicted_price = float(model.predict(input_df)[0])
    return {
        "predicted_price_inr": round(predicted_price, 2),
        "predicted_price_crores": round(predicted_price / 1e7, 2) ,
    }
