# src/features/feature_engineering.py
import pandas as pd
import numpy as np
from typing import Tuple

def basic_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    # date features
    df["month"] = df["date"].dt.month
    df["year"] = df["date"].dt.year
    df["dayofweek"] = df["date"].dt.dayofweek
    # rolling features per store
    df = df.sort_values(["store_id", "date"])
    df["sales_lag_1"] = df.groupby("store_id")["sales"].shift(1)
    df["sales_lag_3"] = df.groupby("store_id")["sales"].shift(3)
    df["sales_roll_mean_3"] = df.groupby("store_id")["sales"].shift(1).rolling(3).mean().reset_index(0, drop=True)
    # fill
    df["sales_lag_1"] = df["sales_lag_1"].fillna(df["sales"].median())
    df["sales_lag_3"] = df["sales_lag_3"].fillna(df["sales"].median())
    df["sales_roll_mean_3"] = df["sales_roll_mean_3"].fillna(df["sales"].median())
    # categorical encoding - simple target encoding placeholder (mean sales per store)
    store_mean = df.groupby("store_id")["sales"].transform("mean")
    df["store_avg_sales"] = store_mean
    # select features
    feature_cols = ["promo", "price", "month", "year", "dayofweek",
                    "sales_lag_1", "sales_lag_3", "sales_roll_mean_3", "store_avg_sales"]
    return df, feature_cols

def prepare_X_y(df: pd.DataFrame, feature_cols):
    X = df[feature_cols].copy()
    y = df["sales"].copy()
    return X, y

