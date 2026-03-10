from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "Phishing URL Detector"
    app_version: str = "1.0.0"
    api_v1_str: str = "/api/v1"
    secret_key: str = "your-secret-key-here-change-in-production"
    # Avoid clashing with common system env var DEBUG (often set to "release").
    debug: bool = Field(default=False, validation_alias="APP_DEBUG")
    database_url: str = "sqlite:///./phishing_detector.db"
    model_path: str = "app/ml/phishing_model.pkl"
    dataset_path: str = "model_training/dataset/phishing_dataset.csv"

    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()
