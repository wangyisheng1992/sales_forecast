# tests/test_feature_engineering.py
import pandas as pd
from src.features.feature_engineering import basic_features

def test_basic_features():
    df = pd.DataFrame({
        "date": pd.to_datetime(["2023-01-31", "2023-02-28", "2023-03-31"]),
        "store_id": ["s1","s1","s1"],
        "promo": [0,1,0],
        "price": [10.0, 11.0, 9.5],
        "sales": [100, 120, 130]
    })
    df2, features = basic_features(df)
    assert "sales_lag_1" in df2.columns
    assert len(features) > 0

