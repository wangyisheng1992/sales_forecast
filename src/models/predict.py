# src/models/predict.py
from src.models.model_utils import load_model
import pandas as pd

def predict(df: pd.DataFrame, model_path: str):
    model = load_model(model_path)
    # assume df already has features columns in same order used by training
    X = df.copy()
    preds = model.predict(X)
    return preds

