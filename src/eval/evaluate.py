# src/eval/evaluate.py
from sklearn.metrics import mean_absolute_error, mean_squared_error
import numpy as np

def regression_metrics(y_true, y_pred):
    mae = mean_absolute_error(y_true, y_pred)
    rmse = mean_squared_error(y_true, y_pred, squared=False)
    mape = np.mean(np.abs((y_true - y_pred) / (y_true + 1e-9))) * 100
    return {"mae": mae, "rmse": rmse, "mape": mape}

