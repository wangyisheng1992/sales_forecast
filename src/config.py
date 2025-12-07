# src/config.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # 数据参数
    data_path: str = "data/sales.csv"
    model_out: str = "models/sales_model.joblib"

    # 模型加载路径（API 用）
    MODEL_PATH: str = "models/sales_model.joblib"

    # 随机种子
    RANDOM_STATE: int = 42

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()

