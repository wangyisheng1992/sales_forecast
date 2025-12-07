# src/api/app.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
import pandas as pd
import logging
from src.utils.logging_config import setup_logging
from src.models.model_utils import load_model
from src.config import settings

setup_logging()
logger = logging.getLogger(__name__)
app = FastAPI(title="Sales Forecast API", version="0.1.0")

class PredictRequestItem(BaseModel):
    date: str  # ISO date
    store_id: str
    promo: int
    price: float
    # optional precomputed features can be added

class PredictResponseItem(BaseModel):
    predicted_sales: float

@app.on_event("startup")
def load():
    global model
    model = load_model(settings.MODEL_PATH)
    logger.info("Model loaded at startup")

@app.post("/predict", response_model=List[PredictResponseItem])
def predict(items: List[PredictRequestItem]):
    try:
        df = pd.DataFrame([it.dict() for it in items])
        # do simple feature creation to match training features
        df["date"] = pd.to_datetime(df["date"])
        from src.features.feature_engineering import basic_features, prepare_X_y
        df_feat, feature_cols = basic_features(df)
        X, _ = prepare_X_y(df_feat, feature_cols)
        preds = model.predict(X)
        return [{"predicted_sales": float(p)} for p in preds]
    except Exception as e:
        logger.exception("Prediction error")
        raise HTTPException(status_code=500, detail=str(e))

