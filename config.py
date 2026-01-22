"""
Конфигурационный файл для проекта MLflow
"""
import os

# Настройки MLflow
MLFLOW_TRACKING_URI = os.getenv("MLFLOW_TRACKING_URI", "file:///./mlruns")
MLFLOW_EXPERIMENT_NAME = os.getenv("MLFLOW_EXPERIMENT_NAME", "house_price_prediction")

# Настройки данных
DATA_DIR = "data"
RAW_DATA_DIR = os.path.join(DATA_DIR, "raw")
PROCESSED_DATA_DIR = os.path.join(DATA_DIR, "processed")

# Настройки моделей
MODELS_DIR = "models"

# Настройки для экспериментов
RANDOM_STATE = 42
TEST_SIZE = 0.2

# Параметры модели по умолчанию
DEFAULT_MODEL_PARAMS = {
    "n_estimators": 100,
    "max_depth": 10,
    "random_state": RANDOM_STATE
}
