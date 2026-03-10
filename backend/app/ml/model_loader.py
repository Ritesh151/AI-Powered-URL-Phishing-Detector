import pickle
import json
import os
from app.core.config import settings
from app.core.logger import logger

model = None
metadata = None

def load_model():
    global model, metadata
    if model is None:
        def _load_from_disk():
            with open(settings.model_path, "rb") as f:
                loaded_model = pickle.load(f)
            metadata_path = os.path.join(os.path.dirname(settings.model_path), "model_metadata.json")
            try:
                with open(metadata_path, "r") as f:
                    loaded_metadata = json.load(f)
            except FileNotFoundError:
                loaded_metadata = {"model_type": type(loaded_model).__name__, "metadata_file": "missing"}
            return loaded_model, loaded_metadata

        try:
            model, metadata = _load_from_disk()
            logger.info("Model loaded successfully")
        except (FileNotFoundError, EOFError, pickle.UnpicklingError) as e:
            logger.warning(f"Model missing/corrupt ({e}); attempting to retrain...")
            from model_training.train_model import main as train_main

            train_main()
            model, metadata = _load_from_disk()
            logger.info("Model retrained and loaded successfully")
        except Exception as e:
            logger.error(f"Error loading model: {e}")
            raise
    return model

def get_model_info():
    load_model()
    return metadata

def reload_model():
    global model, metadata
    model = None
    metadata = None
    load_model()
    logger.info("Model reloaded")
