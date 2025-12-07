# src/data/data_loader.py
import pandas as pd
from typing import Tuple

def load_csv(path: str) -> pd.DataFrame:
    df = pd.read_csv(path, parse_dates=["date"])
    return df

def train_test_split_timebased(df, date_col="date", test_periods=6):
    df_sorted = df.sort_values(date_col)
    unique_dates = sorted(df_sorted[date_col].dt.to_period("M").unique())
    test_dates = unique_dates[-test_periods:]
    train_df = df_sorted[~df_sorted[date_col].dt.to_period("M").isin(test_dates)]
    test_df = df_sorted[df_sorted[date_col].dt.to_period("M").isin(test_dates)]
    return train_df, test_df

