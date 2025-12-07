# src/data/ingest.py
from pathlib import Path
from src.data.data_loader import load_csv
import logging

logger = logging.getLogger(__name__)

def ingest(path: str):
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"Data not found: {p}")
    df = load_csv(str(p))
    logger.info("Ingested data shape: %s", df.shape)
    return df

