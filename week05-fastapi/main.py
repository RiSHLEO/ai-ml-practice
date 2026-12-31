from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from pathlib import Path
import numpy as np
import joblib
import pandas as pd
import asyncio

model = joblib.load(Path(__file__).parent / "model.joblib")

NEIGHBORHOODS = [
    "Blmngtn", "Blueste", "BrDale", "BrkSide", "ClearCr", "CollgCr", "Crawfor",
    "Edwards", "Gilbert", "IDOTRR", "MeadowV", "Mitchel", "NAmes", "NPkVill",
    "NWAmes", "NoRidge", "NridgHt", "OldTown", "SWISU", "Sawyer", "SawyerW",
    "Somerst", "StoneBr", "Timber", "Veenker",
]

app = FastAPI()                      # the whole service

class House(BaseModel):
    OverallQual: int = Field(gt=0, le=10)
    YearBuilt: int
    GrLivArea: float = Field(gt=0)
    GarageCars: int = Field(ge=0)
    TotalBsmtSF: float = Field(ge=0)
    Neighborhood: str
    KitchenQual: str

class Prediction(BaseModel):
    price: float
    currency: str = "USD"

@app.get("/health")                  # when someone visits /health...
def health():                        # ...run this function
    return {"status": "ok"}          # the dictionary is sent back as JSON

@app.get("/log-to-price/{log_price}")
def convert(log_price: float):
    return {"log_price": log_price, "price": round(np.exp(log_price), 2)}

@app.post("/predict")
def predict_price(house: House) -> Prediction:
    if house.Neighborhood not in NEIGHBORHOODS:
        raise HTTPException(status_code=400, detail=f"No neighborhood found called {house.Neighborhood}")
    df = pd.DataFrame([house.model_dump()])      # house -> one-row table
    log_price = model.predict(df)[0]             # table -> log price
    price = round(np.exp(log_price), 2)          # log price -> dollars
    return Prediction(price=price)

@app.get("/slow")
async def slow():
    await asyncio.sleep(2)          # pretend we're waiting for an LLM
    return {"status": "done"}