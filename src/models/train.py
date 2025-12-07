# src/models/train.py
import argparse
import logging
from src.utils.logging_config import setup_logging
from src.data.ingest import ingest
from src.data.data_loader import train_test_split_timebased
from src.features.feature_engineering import basic_features, prepare_X_y
from src.models.model_utils import save_model
from lightgbm import LGBMRegressor
from sklearn.metrics import mean_squared_error
from src.config import settings

logger = logging.getLogger(__name__)

def train(data_path: str, model_out: str = None):
    setup_logging()
    logger.info("Start training pipeline")
    df = ingest(data_path)
    train_df, test_df = train_test_split_timebased(df, test_periods=6)
    train_df, feature_cols = basic_features(train_df)
    test_df, _ = basic_features(test_df)
    X_train, y_train = prepare_X_y(train_df, feature_cols)
    X_test, y_test = prepare_X_y(test_df, feature_cols)
    model = LGBMRegressor(n_estimators=500, random_state=settings.RANDOM_STATE)
    model.fit(X_train, y_train,
              eval_set=[(X_test, y_test)],
              # early_stopping_rounds=20,
              # verbose=False
              )
    preds = model.predict(X_test)
    rmse = mean_squared_error(y_test, preds, squared=False)
    logger.info("Test RMSE: %.4f", rmse)
    out_path = model_out or settings.MODEL_PATH
    save_model(model, out_path)
    logger.info("Saved model to %s", out_path)
    return model, rmse

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-path", required=True)
    parser.add_argument("--model-out", default=None)
    args = parser.parse_args()
    train(args.data_path, args.model_out)

