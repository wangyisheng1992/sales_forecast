# scripts/generate_synthetic.py
import argparse
import pandas as pd
import numpy as np
from pathlib import Path

def generate(n_months=36, n_stores=5, seed=42):
    rng = np.random.RandomState(seed)
    rows = []
    base_dates = pd.date_range(end=pd.Timestamp.today(), periods=n_months, freq='M')
    for store in range(1, n_stores+1):
        trend = rng.normal(loc=1.0 + 0.02*store, scale=0.01, size=n_months).cumsum()
        seasonality = 10 * np.sin(np.linspace(0, 2*np.pi, n_months)) + (store * 2)
        noise = rng.normal(scale=5, size=n_months)
        for i, d in enumerate(base_dates):
            rows.append({
                "date": d.strftime("%Y-%m-%d"),
                "store_id": f"store_{store}",
                "promo": int(rng.rand() < 0.2),
                "price": round(20 + store + rng.normal(scale=2), 2),
                "sales": max(0, int(50 + 5*trend[i] + seasonality[i] + noise[i]))
            })
    df = pd.DataFrame(rows)
    return df

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="data/sales.csv")
    parser.add_argument("--months", type=int, default=48)
    parser.add_argument("--stores", type=int, default=10)
    args = parser.parse_args()
    Path("data").mkdir(parents=True, exist_ok=True)
    df = generate(n_months=args.months, n_stores=args.stores)
    df.to_csv(args.out, index=False)
    print(f"Written synthetic data to {args.out}")

if __name__ == "__main__":
    main()

